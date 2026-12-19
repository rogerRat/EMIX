"""Render six actual head cameras for one recorded seed."""
import fcntl
import json
import os
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image


def render_views(name, seed, folder, config):
    from envs import import_task_env
    from envs.left.left_task_base import CENTERED_BATCH_VARIANTS
    from copy import deepcopy

    dest = folder / "views"
    dest.mkdir(exist_ok=True)
    report = {}
    for camera in CENTERED_BATCH_VARIANTS:
        variant = name + ("_" if camera == "left_oppo_cam" else "_left_") + camera
        task = getattr(import_task_env(variant), variant)()
        opts = deepcopy(config)
        opts.update(task_name=variant, task_config=variant)
        try:
            task.setup_demo(now_ep_num=0, seed=seed, **opts)
            task._update_render()
            task.cameras.update_picture()
            rgb = task.cameras.get_rgb()["head_camera"]["rgb"]
            ids = task.cameras.get_instance_ids()["head_camera"]["instance_id"]
            pixels = {}
            for side in ("left", "right"):
                arm = getattr(task.robot, side + "_entity")
                links = [link.entity.per_scene_id for link in arm.get_links()]
                pixels[side] = int(np.isin(ids, links).sum())
            object_pixels = {k: int((ids == int(k)).sum()) for k in task.spawn_bounds}
            pixels["objects"] = sum(object_pixels.values())
            Image.fromarray(rgb).save(dest / (camera + ".png"))
            report[camera] = dict(seed=seed, pixels=pixels, object_pixels=object_pixels,
                                  object_image_fraction=pixels["objects"] / int(ids.size),
                                  camera_quality_passed=pixels["left"] > 0 and pixels["right"] == 0
                                                  and pixels["objects"] > 0 and bool(np.ptp(rgb)))
            if camera == "cen_arm_front_cam":
                report[camera]["revision"] = "preset-front-v1"
        finally:
            task.close_env()
    (dest / "summary.json").write_text(json.dumps(report, indent=2))
    return report


def publish(root, name, rows, report, folder=None):
    if folder is None:
        # Older running pilots import this module only after finishing seeds.
        import yaml
        batch = yaml.safe_load((root / "configs/scripts/left50.yaml").read_text())["batch"]
        if os.environ.get("LEFT50_RETEST_TASK"):
            batch += "-retry" + os.environ.get("LEFT50_RETEST_NUMBER", "1")
        folder = root / "outputs/left50" / batch / name
    # Several acceptance sessions may finish together. Serialize document
    # updates and git operations so each result is retained and pushed.
    lock_path = root / ".git" / "left50-publish.lock"
    with lock_path.open("a") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        _publish_locked(root, name, rows, report, folder)


def _publish_locked(root, name, rows, report, folder):
    doc = root / "docs/SingleArmTaskDev.md"
    visible = sum(v["camera_quality_passed"] for v in report.values())
    planned = sum(bool(row.get("plan")) for row in rows)
    successes = planned
    original = sum(bool(row.get("original")) for row in rows)
    stationary = sum(bool(row.get("stationary")) for row in rows)
    lines = doc.read_text().splitlines()
    for i, line in enumerate(lines):
        if line.startswith(f"| `{name}` |"):
            lines[i] = (f"| `{name}` | "
                        + ("规划达标" if successes >= 10 else "规划未达标")
                        + f" | {successes} / {len(rows)} | 原判据 {original}/{len(rows)}，右臂静止 {stationary}/{len(rows)}；六视角质量指标 {visible}/6（独立指标）；批次 `{folder.relative_to(root)}`。 |")
            break
    if "-retry" in folder.parent.name:
        artifact = str(folder.relative_to(root))
        entry = f"| `{name}` | {successes}/{len(rows)} | {original}/{len(rows)}；右臂静止 {stationary}/{len(rows)}；视角质量 {visible}/6 | `{artifact}` |"
        if entry not in lines:
            heading = "## 重测实测记录"
            if heading not in lines:
                lines.extend(["", heading, "", "| 任务 | 规划成功 seed | 原判据 / 右臂静止 / 视角质量 | 输出目录 |",
                              "|---|---:|---:|---|"])
            lines.append(entry)
    doc.write_text("\n".join(lines) + "\n")
    rel = str(doc.relative_to(root))
    if subprocess.run(["git","diff","--quiet","--",rel], cwd=root).returncode:
        subprocess.run(["git","commit","--only","-m",f"Record {name} seed and view results","--",rel], cwd=root, check=True)
    git_env = os.environ.copy()
    for key in ("LD_LIBRARY_PATH", "LD_PRELOAD"):
        git_env.pop(key, None)
    git_env["PATH"] = "/usr/bin:/bin"
    subprocess.run(["/usr/bin/git", "push", "origin", "HEAD:dev/ev-dg"],
                   cwd=root, env=git_env, check=True)
