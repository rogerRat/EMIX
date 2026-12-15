"""Refresh published front views after the camera position changes."""
import json
import os
from pathlib import Path
import sys

import numpy as np
from PIL import Image
import yaml

ROOT = Path(__file__).resolve().parents[3]
TWIN = ROOT / "third_party/RoboTwin"
REVISION = "preset-front-v1"
CAMERA = "cen_arm_front_cam"


def main():
    os.chdir(TWIN)
    sys.path.insert(0, str(TWIN))
    from envs import import_task_env, task_config_yml_path
    from script.collect_data import get_embodiment_config

    robot = yaml.safe_load(Path("task_config/_embodiment_config.yml").read_text())["piper"]["file_path"]
    summaries = sorted((ROOT / "outputs/left50").glob("centered-v1*/**/views/summary.json"))
    for summary in summaries:
        if not (summary.parent / ".published").exists():
            continue
        report = json.loads(summary.read_text())
        if report[CAMERA].get("revision") == REVISION:
            continue
        name = summary.parent.parent.name
        seed = report[CAMERA]["seed"]
        variant = name + "_left_" + CAMERA
        config = yaml.safe_load(Path(task_config_yml_path(variant)).read_text())
        for side in ("left", "right"):
            config[side + "_robot_file"] = robot
            config[side + "_embodiment_config"] = get_embodiment_config(robot)
        config.update(task_name=variant, task_config=variant, save_path=str(summary.parent.parent),
                      embodiment_name="piper+piper", need_plan=True, save_data=False,
                      embodiment_dis=0.6, dual_arm_embodied=False)
        task = getattr(import_task_env(variant), variant)()
        try:
            task.setup_demo(now_ep_num=0, seed=seed, **config)
            task._update_render()
            task.cameras.update_picture()
            rgb = task.cameras.get_rgb()["head_camera"]["rgb"]
            ids = task.cameras.get_instance_ids()["head_camera"]["instance_id"]
            pixels = {}
            for side in ("left", "right"):
                arm = getattr(task.robot, side + "_entity")
                links = [link.entity.per_scene_id for link in arm.get_links()]
                pixels[side] = int(np.isin(ids, links).sum())
            pixels["objects"] = int(np.isin(ids, [int(k) for k in task.spawn_bounds]).sum())
            image = summary.parent / (CAMERA + ".png")
            old = summary.parent / (CAMERA + "-original.png")
            if not old.exists():
                old.write_bytes(image.read_bytes())
            Image.fromarray(rgb).save(image)
            report[CAMERA] = dict(seed=seed, pixels=pixels, revision=REVISION,
                                  passed=pixels["left"] > 0 and pixels["right"] == 0
                                  and pixels["objects"] > 0 and bool(np.ptp(rgb)))
            summary.write_text(json.dumps(report, indent=2))
            print(f"{name}: seed={seed} pixels={pixels}", flush=True)
        finally:
            task.close_env()
    print("Front view refresh finished", flush=True)


if __name__ == "__main__":
    main()
