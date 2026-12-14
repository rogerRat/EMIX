#!/usr/bin/env python3
"""Prepare and run the ten-task PI0.5 BAAI 40k evaluation."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "configs/scripts/pi05_baai_eval_40k.yaml"
GENERATED = ROOT / "configs/scripts/pi05_baai_eval_40k"
OUTPUT = ROOT / "outputs/pi05-baai-eval-40k"


def load_spec() -> dict:
    return yaml.safe_load(SPEC.read_text(encoding="utf-8"))


def make_eval_config(spec: dict, task: str) -> dict:
    evaluation = spec["evaluation"]
    return {
        "dataset": {
            "repo_id": task,
            "root": str(Path(spec["sources"]["dataset_root"]) / task),
        },
        "evaluation": {
            "checkpoint": evaluation["checkpoint"],
            "output_dir": str(OUTPUT / "eval" / task),
            "benchmark_root": evaluation["benchmark_root"],
            "task_name": task,
            "task_config": task,
            "task_prompt": spec["sources"]["prompts"][task],
            "piper_distance": evaluation["piper_distance"],
            "episodes": evaluation["episodes"],
            "seed": evaluation["seed"],
            "device": evaluation["device"],
            "save_video": evaluation["save_video"],
            "video_fps": evaluation["video_fps"],
        },
        "protocol": {**spec["protocol"], "task": task},
    }


def prepare(spec: dict) -> None:
    tasks = spec["sources"]["tasks"]
    if len(tasks) != 10 or len(set(tasks)) != 10:
        raise RuntimeError("Expected exactly ten unique tasks")
    if set(spec["sources"]["prompts"]) != set(tasks):
        raise RuntimeError("Task prompts do not match the ten tasks")
    GENERATED.mkdir(parents=True, exist_ok=True)
    for task in tasks:
        path = GENERATED / f"eval_{task}.yaml"
        path.write_text(yaml.safe_dump(make_eval_config(spec, task), sort_keys=False), encoding="utf-8")
    print(f"Prepared {len(tasks)} task configs in {GENERATED}", flush=True)


def mock(spec: dict) -> None:
    evaluation = spec["evaluation"]
    checkpoint = Path(evaluation["checkpoint"])
    model = checkpoint / "model.safetensors"
    if not model.is_file() or model.stat().st_size != 7473096344:
        raise RuntimeError(f"40k model is missing or incomplete: {model}")
    for filename in ("config.json", "dataset_stats.json", "train_config.json"):
        if not (checkpoint / filename).is_file():
            raise RuntimeError(f"Checkpoint file is missing: {filename}")
    policy_config = json.loads((checkpoint / "config.json").read_text(encoding="utf-8"))
    if policy_config.get("n_obs_steps") != 1 or policy_config.get("type") != evaluation.get("policy_type", "pi05"):
        raise RuntimeError("Checkpoint policy configuration is not PI0.5 with one observation step")
    benchmark = Path(evaluation["benchmark_root"])
    if not (benchmark / "assets/embodiments/piper/config.yml").is_file():
        raise RuntimeError("RoboTwin assets are missing")
    for path in (Path(evaluation["policy_environment"]) / "bin/python", Path(evaluation["simulator_python"])):
        if not path.is_file():
            raise RuntimeError(f"Evaluation environment is missing: {path}")
    for task in spec["sources"]["tasks"]:
        dataset = Path(spec["sources"]["dataset_root"]) / task
        if not (dataset / "meta/info.json").is_file() or not (dataset / "data/chunk-000/file-000.parquet").is_file():
            raise RuntimeError(f"Dataset metadata or state parquet is missing: {dataset}")
        config = benchmark / "task_config/left/left_oppo_cam" / f"{task}.yml"
        if not config.is_file():
            raise RuntimeError(f"RoboTwin task config is missing: {config}")
    print("Validated checkpoint, ten datasets, RoboTwin configs, assets, and environments", flush=True)


def completed(task: str, checkpoint: Path, episodes: int) -> bool:
    for path in (OUTPUT / "eval" / task).glob("*/metrics.json"):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if data.get("episodes") == episodes and Path(data["checkpoint"]).resolve() == checkpoint.resolve():
                return True
        except (OSError, ValueError, KeyError):
            continue
    return False


def run(spec: dict) -> None:
    evaluation = spec["evaluation"]
    checkpoint = Path(evaluation["checkpoint"]).resolve()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    logs = Path(evaluation.get("log_root", OUTPUT / "logs"))
    logs.mkdir(parents=True, exist_ok=True)
    manifest = {
        "protocol": spec["protocol"],
        "source_config": str(SPEC),
        "checkpoint": str(checkpoint),
        "tasks": spec["sources"]["tasks"],
        "episodes_per_task": evaluation["episodes"],
        "simulator_python": evaluation["simulator_python"],
        "policy_environment": evaluation["policy_environment"],
        "command": f"python scripts/experiment.py {spec['protocol']['name']} --mode run",
    }
    (OUTPUT / "run_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    env = os.environ.copy()
    env["HF_HOME"] = "/root/autodl-tmp/hf-cache"
    env["HF_HUB_OFFLINE"] = "1"
    env["EMIX_POLICY_WORKER_ENV"] = evaluation["policy_environment"]
    env["PYTHONPATH"] = str(ROOT)
    for task in spec["sources"]["tasks"]:
        if completed(task, checkpoint, evaluation["episodes"]):
            print(f"Already complete: {task}", flush=True)
            continue
        simulator_env = str(Path(evaluation["simulator_python"]).parents[1])
        command = ["/root/miniconda3/bin/conda", "run", "--no-capture-output", "-p", simulator_env, "python", "-u", "evaluation/evaluate.py", "--config", str(GENERATED / f"eval_{task}.yaml")]
        log_path = logs / f"{task}.log"
        print(f"Starting {task}: {log_path}", flush=True)
        with log_path.open("a", encoding="utf-8") as handle:
            handle.write(f"\n=== command: {command} ===\n")
            handle.flush()
            result = subprocess.run(command, cwd=ROOT, env=env, stdout=handle, stderr=subprocess.STDOUT)
        if result.returncode != 0 or not completed(task, checkpoint, evaluation["episodes"]):
            raise RuntimeError(f"Evaluation failed for {task}; exit={result.returncode}; log={log_path}")
        print(f"Complete: {task}", flush=True)
    (OUTPUT / ".complete").write_text(f"Ten task PI0.5 {spec['protocol']['checkpoint_step']} evaluation complete\n", encoding="utf-8")
    print("All ten task evaluations complete", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", required=True, choices=("prepare", "mock", "run"))
    args = parser.parse_args()
    spec = load_spec()
    prepare(spec)
    if args.mode in ("mock", "run"):
        mock(spec)
    if args.mode == "run":
        run(spec)


if __name__ == "__main__":
    main()
