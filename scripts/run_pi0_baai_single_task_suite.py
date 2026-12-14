#!/usr/bin/env python3
"""Run the twenty isolated PI0 baseline/EMIX models sequentially."""

from __future__ import annotations

import argparse
import os
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs/scripts/pi0_baai_single_task_suite.yaml"
OUTPUT_ROOT = ROOT / "outputs/pi0-baai-single-task-suite"
LOG_ROOT = ROOT / "logs/pi0-baai-single-task-suite"
_CHILD = None


def _log(message: str) -> None:
    timestamp = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    print(f"{timestamp}-[pi0-single-task-suite]-[queue]-{message}", flush=True)


def _handle_signal(signum, frame) -> None:
    child = _CHILD
    if child is not None and child.poll() is None:
        _log(f"received signal={signum}; interrupting active model process")
        child.send_signal(signal.SIGINT)
        child.wait()
    raise SystemExit(128 + signum)


def _run_one(variant: str, task: str, index: int, total: int) -> None:
    global _CHILD
    output = ROOT / "outputs/pi0-baai-single-task" / task / variant
    checkpoint = output / "checkpoints/last/pretrained_model/model.safetensors"
    marker = output / ".complete"
    if marker.is_file():
        if not checkpoint.is_file() or checkpoint.stat().st_size < 1024:
            raise RuntimeError(f"Completion marker lacks a valid last model: {output}")
        _log(f"skip completed {index}/{total} variant={variant} task={task}")
        return

    LOG_ROOT.mkdir(parents=True, exist_ok=True)
    log_path = LOG_ROOT / f"{index:02d}-{variant}-{task}.log"
    command = [
        sys.executable, "-u", str(ROOT / "scripts/experiment.py"),
        "pi0-baai-single-task", "--mode", "run",
        "--variant", variant, "--task", task,
    ]
    _log(f"start {index}/{total} variant={variant} task={task} log={log_path}")
    started = time.monotonic()
    with log_path.open("ab") as log_file:
        _CHILD = subprocess.Popen(
            command, cwd=ROOT, env=os.environ.copy(),
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, bufsize=0,
        )
        assert _CHILD.stdout is not None
        while True:
            chunk = _CHILD.stdout.read(8192)
            if not chunk:
                break
            sys.stdout.buffer.write(chunk)
            sys.stdout.buffer.flush()
            log_file.write(chunk)
            log_file.flush()
        result = _CHILD.wait()
    _CHILD = None
    elapsed_hours = (time.monotonic() - started) / 3600.0
    if result != 0:
        raise RuntimeError(
            f"model failed with exit={result}: variant={variant}, task={task}; "
            f"resume through the same queue after inspecting {output}"
        )
    if not checkpoint.is_file() or checkpoint.stat().st_size < 1024:
        raise RuntimeError(f"Training exited successfully without last model: {checkpoint}")
    marker.touch()
    _log(
        f"complete {index}/{total} variant={variant} task={task} "
        f"elapsed={elapsed_hours:.2f}h output={output}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", required=True, choices=("prepare", "mock", "run"))
    args = parser.parse_args()
    payload = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    tasks = payload["tasks"]
    variants = payload["variants"]
    if len(tasks) != 10 or len(set(tasks)) != 10:
        raise ValueError("The suite must contain exactly ten distinct tasks")
    if variants != ["baseline", "emix"]:
        raise ValueError("Expected the PI0 baseline and EMIX variants in that order")
    plan = [(variant, task) for task in tasks for variant in variants]
    _log(f"plan models={len(plan)} tasks={len(tasks)} order=per-task-baseline-then-emix")
    if args.mode == "prepare":
        for number, (variant, task) in enumerate(plan, 1):
            _log(f"planned {number}/{len(plan)} variant={variant} task={task}")
        return
    if args.mode == "mock":
        task = tasks[0]
        for variant in variants:
            subprocess.run([
                sys.executable, "-u", str(ROOT / "scripts/experiment.py"),
                "pi0-baai-single-task", "--mode", "mock",
                "--variant", variant, "--task", task,
            ], cwd=ROOT, check=True)
        return

    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    signal.signal(signal.SIGINT, _handle_signal)
    signal.signal(signal.SIGTERM, _handle_signal)
    for number, (variant, task) in enumerate(plan, 1):
        _run_one(variant, task, number, len(plan))
    (OUTPUT_ROOT / ".complete").touch()
    _log(f"all models complete count={len(plan)} output={OUTPUT_ROOT}")


if __name__ == "__main__":
    main()
