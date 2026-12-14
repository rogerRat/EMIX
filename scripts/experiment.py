#!/usr/bin/env python3
"""Single entry point for supported experiment protocols."""

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROTOCOLS = {
    "multi-v0": "run_multi_v0.py",
    "multi-v1-scratch": "run_multi_v1_scratch.py",
    "v0-pi05-paramsearch": "run_v0_pi05_paramsearch.py",
    "v0-pi05-100k": "run_v0_pi05_100k.py",
    "v0-pi05-continue-400k": "run_v0_pi05_continue_400k.py",
    "v0-pi05-accum300k": "run_v0_pi05_accum300k.py",
    "pi05-baai-emix": "run_pi05_baai_emix.py",
    "pi05-baai-baseline": "run_pi05_baai_baseline.py",
    "pi0-baai-emix": "run_pi0_baai_emix.py",
    "pi0-baai-baseline": "run_pi0_baai_baseline.py",
    "pi0-baai-single-task": "run_pi0_baai_single_task.py",
    "pi0-baai-single-task-suite": "run_pi0_baai_single_task_suite.py",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("protocol", choices=PROTOCOLS)
    parser.add_argument("--mode", required=True, choices=("prepare", "mock", "run"))
    args, runner_args = parser.parse_known_args()
    os.chdir(ROOT)
    command = [
        sys.executable, "-u", str(ROOT / "scripts" / PROTOCOLS[args.protocol]),
        "--mode", args.mode, *runner_args,
    ]
    os.execv(sys.executable, command)


if __name__ == "__main__":
    main()
