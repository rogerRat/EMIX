"""Fixed-denominator planner pilot. Re-exec between families to release CUDA."""
import argparse
import importlib
import json
import os
from pathlib import Path
import sys
import time
import traceback

import yaml

ROOT = Path(__file__).resolve().parents[3]
TWIN = ROOT / "third_party/RoboTwin"
CFG = yaml.safe_load((ROOT / "configs/scripts/left50.yaml").read_text())
RETEST = os.environ.get("LEFT50_RETEST_TASK")
OUT = ROOT / "outputs/left50" / CFG["batch"]
if RETEST:
    retry_number = os.environ.get("LEFT50_RETEST_NUMBER", "1")
    if not retry_number.isdecimal() or int(retry_number) < 1:
        raise ValueError("LEFT50_RETEST_NUMBER must be a positive integer")
    OUT = OUT.with_name(OUT.name + "-retry" + retry_number)
START = time.monotonic()


def log(stage, message):
    print(f"{time.strftime('%F %T')}-[pilot]-[{stage}]-[{message}]", flush=True)


def describe_action(action):
    detail = {"kind": str(getattr(action, "action", type(action).__name__))}
    target_pose = getattr(action, "target_pose", None)
    if target_pose is not None:
        detail["target_pose"] = [round(float(value), 5) for value in target_pose]
    gripper_pos = getattr(action, "target_gripper_pos", None)
    if gripper_pos is not None:
        detail["target_gripper_pos"] = round(float(gripper_pos), 5)
    args = getattr(action, "args", None)
    if args:
        detail["args"] = {str(key): repr(value)[:128] for key, value in args.items()}
    return detail


def describe_action_group(group):
    if group is None:
        return None
    if not isinstance(group, (tuple, list)) or len(group) != 2:
        return repr(group)[:512]
    arm_tag, actions = group
    return {
        "arm": str(getattr(arm_tag, "arm", arm_tag)),
        "actions": [describe_action(action) for action in actions] if actions else [],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", required=True, choices=["prepare", "run"])
    args = parser.parse_args()
    os.chdir(TWIN)
    sys.path.insert(0, str(TWIN))
    from envs import import_task_env, task_config_yml_path
    from envs.left.left_task_base import CENTERED_BATCH_VARIANTS, SceneInitRejectError
    from envs._base_task import UnStableError
    from script.collect_data import get_embodiment_config

    tasks = sorted(p.name.removesuffix("_left_cen_arm_top_cam.py")
                   for p in Path("envs/left/cen_arm_top_cam").glob("*_left_cen_arm_top_cam.py"))
    log("start", f"{CFG} families={len(tasks)} output={OUT}")
    if len(tasks) != 45:
        raise ValueError(tasks)
    if RETEST and RETEST not in tasks:
        raise ValueError(RETEST)
    for name in ([RETEST] if RETEST else tasks):
        if (OUT / name / "views/.published").exists() and args.mode == "run":
            continue
        for camera in CENTERED_BATCH_VARIANTS:
            variant = name + ("_" if camera == "left_oppo_cam" else "_left_") + camera
            cls = getattr(import_task_env(variant), variant)
            if cls.camera_variant != camera or not Path(task_config_yml_path(variant)).is_file():
                raise ValueError(variant)
            if camera == CFG["camera"]:
                task, selected = cls(), variant
        if args.mode == "prepare":
            continue
        folder = OUT / name
        folder.mkdir(parents=True, exist_ok=True)
        config = yaml.safe_load(Path(task_config_yml_path(selected)).read_text())
        robot = yaml.safe_load(Path("task_config/_embodiment_config.yml").read_text())["piper"]["file_path"]
        for side in ("left", "right"):
            config[side + "_robot_file"] = robot
            config[side + "_embodiment_config"] = get_embodiment_config(robot)
        config.update(task_name=selected, task_config=selected, save_path=str(folder),
                      embodiment_name="piper+piper", need_plan=True, save_data=False,
                      embodiment_dis=0.6, dual_arm_embodied=False)
        original = getattr(importlib.import_module("envs." + name), name)
        results = folder / "seeds.jsonl"
        rows = [json.loads(line) for line in results.read_text().splitlines()] if results.exists() else []
        for row in rows:
            row["success"] = bool(row.get("plan"))
        if [r["seed"] for r in rows] != list(range(len(rows))):
            raise ValueError("Non-contiguous seed records")
        start = len(rows)
        last = 0
        for seed in range(start, CFG["seeds"]):
            row = dict(seed=seed, success=False)
            try:
                task.setup_demo(now_ep_num=seed, seed=seed, **config)
                row["bounds"] = task.spawn_bounds
                layout = getattr(task, "left50_layout", None)
                if layout is not None:
                    row["layout"] = layout
                original_grasp_actor = task.grasp_actor
                def traced_grasp_actor(actor, *args, **kwargs):
                    try:
                        return original_grasp_actor(actor, *args, **kwargs)
                    except AssertionError:
                        row["planner_failure_actor"] = str(getattr(actor, "name", type(actor).__name__))
                        arm_tag = kwargs.get("arm_tag", args[0] if args else None)
                        row["planner_failure_arm"] = str(getattr(arm_tag, "arm", arm_tag))
                        raise
                task.grasp_actor = traced_grasp_actor
                original_move = type(task).move.__get__(task, type(task))
                move_index = 0

                def traced_move(actions_by_arm1=None, actions_by_arm2=None, save_freq=-1):
                    nonlocal move_index
                    current_move_index = move_index
                    move_index += 1
                    was_plannable = bool(task.plan_success)
                    def record_failure(error=None):
                        event = {
                            "move_index": current_move_index,
                            "arm1": describe_action_group(actions_by_arm1),
                            "arm2": describe_action_group(actions_by_arm2),
                        }
                        if error is not None:
                            event["exception"] = str(error)
                        row.setdefault("failure_actions", []).append(event)
                        row.setdefault("failure_action", event)

                    try:
                        result = original_move(actions_by_arm1, actions_by_arm2, save_freq=save_freq)
                    except AssertionError as error:
                        if was_plannable and str(error) == "target_pose cannot be None for move action.":
                            record_failure(error)
                        raise
                    if was_plannable and not task.plan_success:
                        record_failure()
                    return result

                task.move = traced_move
                task.play_once()
                row.update(plan=bool(task.plan_success), original=bool(original.check_success(task)),
                           stationary=bool(task.right_arm_stationary()))
                # Planning uses simulator state and is independent of camera visibility.
                # Preserve the source predicate and idle-arm check as separate results.
                row["success"] = bool(row["plan"])
            except (SceneInitRejectError, UnStableError) as error:
                row["reject"] = str(error)
            except AssertionError as error:
                if str(error) != "target_pose cannot be None for move action.":
                    raise
                row["planner_error"] = str(error)
                log(name, f"seed={seed} failed: grasp planner returned no pre-grasp pose")
            except Exception:
                traceback.print_exc()
                raise
            finally:
                task.__dict__.pop("move", None)
                task.__dict__.pop("grasp_actor", None)
                if hasattr(task, "scene"):
                    task.close_env()
            with results.open("a") as stream:
                print(json.dumps(row), file=stream)
            rows.append(row)
            now = time.monotonic()
            if now - last >= CFG["heartbeat_seconds"]:
                eta = (now - START) * (CFG["seeds"] - len(rows)) / (len(rows) - start)
                log(name, f"{len(rows)}/{CFG['seeds']} successes={sum(r['success'] for r in rows)} ETA={eta/60:.1f} min")
                last = now
            if (len(rows) - start) == 10 and len(rows) < CFG["seeds"]:
                os.execv(sys.executable, [sys.executable, "-u", __file__, "--mode", "run"])
        planned = sum(bool(r.get("plan")) for r in rows)
        count = planned
        original_successes = sum(bool(r.get("original")) for r in rows)
        stationary_successes = sum(bool(r.get("stationary")) for r in rows)
        summary = dict(task=name, attempts=len(rows), successes=count, rate=count / len(rows),
                       passed=count >= CFG["minimum_successes"], planning_successes=planned,
                       planning_rate=planned / len(rows),
                       planning_passed=planned >= CFG["minimum_successes"],
                       original_successes=original_successes,
                       stationary_successes=stationary_successes,
                       acceptance_rule="planning_success_only")
        (folder / "summary.json").write_text(json.dumps(summary, indent=2))
        from views import render_views, publish
        seed = next((r["seed"] for r in rows if r["success"]),
                    next((r["seed"] for r in rows if "bounds" in r), 0))
        report = render_views(name, seed, folder, config)
        publish(ROOT, name, rows, report, folder)
        (folder / "views/.published").touch()
        (folder / ".complete").touch()
        log("end", f"{summary} elapsed={time.monotonic()-START:.1f}s output={folder}")
        os.execv(sys.executable, [sys.executable, "-u", str(Path(__file__).resolve()), "--mode", "run"])
    if args.mode == "run" and not RETEST:
        (OUT / ".complete").touch()
    log("end", f"elapsed={time.monotonic()-START:.1f}s output={OUT}")


if __name__ == "__main__":
    main()
