#!/usr/bin/env python3
"""Download and evaluate BAAI PI0.5 checkpoints at 30k, 20k, and 10k."""
from __future__ import annotations

import argparse
import copy
import json
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import run_pi05_baai_eval_40k as evaluator

SPEC = ROOT / "configs/scripts/pi05_baai_eval_30k_20k_10k.yaml"
OUTPUT = ROOT / "outputs/pi05-baai-eval-30k-20k-10k"
DOWNLOAD = ROOT / "scripts/download_pi05_checkpoints.sh"


def load_spec() -> dict:
    return yaml.safe_load(SPEC.read_text(encoding="utf-8"))


def step_spec(source: dict, step: int) -> dict:
    spec = copy.deepcopy(source)
    spec["protocol"]["checkpoint_step"] = step
    spec["evaluation"]["checkpoint"] = str(
        ROOT / f"outputs/pi05-baai-baseline/checkpoints/{step:06d}/pretrained_model"
    )
    return spec


def select_step(step: int) -> None:
    evaluator.SPEC = SPEC
    evaluator.GENERATED = ROOT / f"configs/scripts/pi05_baai_eval_30k_20k_10k/{step:06d}"
    evaluator.OUTPUT = OUTPUT / f"{step:06d}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", required=True, choices=("prepare", "mock", "run"))
    args = parser.parse_args()
    source = load_spec()
    steps = source["protocol"]["checkpoint_steps"]
    if steps != [30000, 20000, 10000]:
        raise RuntimeError("Expected checkpoint order 30k, 20k, 10k")
    for step in steps:
        select_step(step)
        evaluator.prepare(step_spec(source, step))
    if args.mode == "prepare":
        return
    if args.mode == "mock":
        print("Prepared three ten-task protocols; checkpoint files are validated during run", flush=True)
        return
    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / "run_manifest.json").write_text(
        json.dumps({
            "source_config": str(SPEC),
            "checkpoint_steps": steps,
            "evaluation_seed": source["evaluation"]["seed"],
            "episodes_per_task": source["evaluation"]["episodes"],
            "command": "python scripts/experiment.py pi05-baai-eval-30k-20k-10k --mode run",
            "output": str(OUTPUT),
        }, indent=2), encoding="utf-8"
    )
    for step in steps:
        select_step(step)
        spec = step_spec(source, step)
        print(f"Downloading checkpoint {step:06d}", flush=True)
        subprocess.run(["bash", str(DOWNLOAD), f"{step:06d}"], cwd=ROOT, check=True)
        evaluator.mock(spec)
        print(f"Evaluating checkpoint {step:06d}", flush=True)
        evaluator.run(spec)
    (OUTPUT / ".complete").write_text("30k, 20k, and 10k evaluations complete\n", encoding="utf-8")
    print("All three checkpoints and thirty task evaluations complete", flush=True)


if __name__ == "__main__":
    main()
