#!/usr/bin/env python3
"""Wait for setup completion events, then smoke test and evaluate all ten tasks."""
from __future__ import annotations

import ctypes
import os
import subprocess
import sys
import traceback
from pathlib import Path

ROOT = Path("/root/EMIX")
LOGS = Path("/root/autodl-tmp/EMIX/job-logs")
REQUIRED = ("install-isolated", "download-pi05-40k", "download-assets")
POLICY_PYTHON = "/root/autodl-tmp/conda-envs/emix/bin/python"
TWIN_PYTHON = "/root/autodl-tmp/conda-envs/emix-twin/bin/python"
TASK = "blocks_ranking_rgb_left_oppo_cam"


def wait_for_setup() -> None:
    libc = ctypes.CDLL("libc.so.6", use_errno=True)
    fd = libc.inotify_init1(0)
    if fd < 0:
        raise OSError(ctypes.get_errno(), "inotify_init1 failed")
    mask = 0x00000008 | 0x00000100 | 0x00000080
    if libc.inotify_add_watch(fd, os.fsencode(LOGS), mask) < 0:
        raise OSError(ctypes.get_errno(), "inotify_add_watch failed")
    try:
        while True:
            statuses = {}
            for name in REQUIRED:
                path = LOGS / f"{name}.exit"
                if path.is_file():
                    statuses[name] = int(path.read_text(encoding="utf-8").strip())
            failed = {name: status for name, status in statuses.items() if status != 0}
            if failed:
                raise RuntimeError(f"Setup failed: {failed}")
            if len(statuses) == len(REQUIRED):
                print("All setup jobs completed successfully", flush=True)
                return
            os.read(fd, 4096)
    finally:
        os.close(fd)


def main() -> None:
    wait_for_setup()
    env = os.environ.copy()
    env["HF_HOME"] = "/root/autodl-tmp/hf-cache"
    env["HF_HUB_OFFLINE"] = "1"
    env["EMIX_POLICY_WORKER_ENV"] = "/root/autodl-tmp/conda-envs/emix"
    env["PYTHONPATH"] = str(ROOT)
    print("Validating ten-task evaluation protocol", flush=True)
    subprocess.run([POLICY_PYTHON, "-u", "scripts/experiment.py", "pi05-baai-eval-40k", "--mode", "mock"], cwd=ROOT, env=env, check=True)
    smoke = ROOT / "outputs/pi05-baai-eval-40k/smoke"
    smoke.mkdir(parents=True, exist_ok=True)
    smoke_log = smoke / f"{TASK}.log"
    command = [
        "/root/miniconda3/bin/conda", "run", "--no-capture-output", "-p",
        "/root/autodl-tmp/conda-envs/emix-twin", "python", "-u",
        "evaluation/evaluate.py", "--config",
        str(ROOT / "configs/scripts/pi05_baai_eval_40k" / f"eval_{TASK}.yaml"),
        "--episodes", "1", "--output-dir", str(smoke / TASK),
    ]
    print(f"Running one-episode smoke test: {smoke_log}", flush=True)
    with smoke_log.open("w", encoding="utf-8") as handle:
        subprocess.run(command, cwd=ROOT, env=env, stdout=handle, stderr=subprocess.STDOUT, check=True)
    print("Smoke test complete; launching full ten-task evaluation", flush=True)
    subprocess.run([POLICY_PYTHON, "-u", "scripts/experiment.py", "pi05-baai-eval-40k", "--mode", "run"], cwd=ROOT, env=env, check=True)
    print("Full ten-task evaluation complete", flush=True)


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        traceback.print_exc()
        status = 1
    else:
        status = 0
    (LOGS / "evaluation-pipeline.exit").write_text(f"{status}\n", encoding="utf-8")
    sys.exit(status)
