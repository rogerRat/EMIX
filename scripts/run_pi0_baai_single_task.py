#!/usr/bin/env python3
"""Prepare and launch one isolated PI0 task/variant training run."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import run_pi0_baai_baseline as baseline_runner
import run_pi0_baai_emix as emix_runner

GENERATED = ROOT / "configs/scripts/pi0_baai_single_task/generated.yaml"
DATA_ROOT = ROOT / "data/pi0-baai-single-task"


def _spec_for(variant: str, task: str) -> dict:
    source = (
        ROOT / "configs/scripts/pi0_baai_baseline.yaml"
        if variant == "baseline"
        else ROOT / "configs/scripts/pi0_baai_emix.yaml"
    )
    spec = yaml.safe_load(source.read_text(encoding="utf-8"))
    available = list(spec["sources"]["tasks"])
    if task not in available:
        raise ValueError(f"Unknown PI0 task {task!r}; expected one of {available}")
    spec["sources"]["tasks"] = [task]
    spec["protocol"]["name"] = f"pi0-baai-single-task/{task}/{variant}"
    spec["protocol"]["task"] = task
    spec["protocol"]["variant"] = variant
    return spec


def _prepare(variant: str, task: str) -> tuple[dict, dict]:
    spec = _spec_for(variant, task)
    baseline_runner.GENERATED = GENERATED
    emix_runner.GENERATED = GENERATED
    if variant == "baseline":
        config = baseline_runner._prepare(spec)
    else:
        baseline_spec = yaml.safe_load(
            (ROOT / "configs/scripts/pi0_baai_baseline.yaml").read_text(encoding="utf-8")
        )
        if spec["training"] != baseline_spec["training"]:
            raise ValueError("PI0 baseline and EMIX training settings must match")
        task_root = DATA_ROOT / task
        emix_runner.MANIFEST = task_root / "manifest.json"
        emix_runner.REUSABLE_PAIRS = task_root / "pooled_pairs.npy"
        config = emix_runner.prepare(spec)
    return config, spec


def _mock(variant: str, config: dict) -> None:
    if variant == "baseline":
        baseline_runner._mock(config)
        return
    emix_runner.mock(config)
    parsed = __import__(
        "embodied_mixup.policies.train", fromlist=["_build_train_config"]
    )._build_train_config(config, GENERATED)
    if parsed.dataset_repo_ids != list(config["dataset"]["repo_ids"]):
        raise RuntimeError("EMIX dataset source list differs from the requested task")
    if len(parsed.dataset_repo_ids) != 1:
        raise RuntimeError("Single-task EMIX received more than one source task")


def _run_emix(config: dict, spec: dict) -> None:
    import torch
    from huggingface_hub import hf_hub_download

    if not torch.cuda.is_available():
        raise RuntimeError("The submitted job has no CUDA GPU")
    properties = torch.cuda.get_device_properties(0)
    if properties.total_memory < 70 * 1024**3:
        raise RuntimeError(f"Expected an 80 GB GPU, got {properties.name}")
    print(f"GPU: {properties.name}, {properties.total_memory / 1024**3:.1f} GiB", flush=True)
    hf_hub_download(repo_id=spec["training"]["pretrained_path"], filename="model.safetensors")
    hf_hub_download(repo_id="google/paligemma-3b-pt-224", filename="config.json")
    output_dir = Path(config["output_dir"])
    last = output_dir / "checkpoints/last"
    args = [
        sys.executable, "-u", str(ROOT / "train/train.py"),
        "--config", str(GENERATED),
        "--seed", str(spec["protocol"]["training_seed"]),
    ]
    if last.is_symlink():
        args.extend(["--resume_from", str(last.resolve())])
        print(f"Resuming from {last.resolve()}", flush=True)
    else:
        baseline_runner._clear_stale_output_metadata(output_dir)
    print(
        f"Launching single-task PI0 EMIX: task={spec['protocol']['task']} "
        f"output={output_dir}",
        flush=True,
    )
    os.chdir(ROOT)
    os.execv(sys.executable, args)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", required=True, choices=("prepare", "mock", "run"))
    parser.add_argument("--variant", required=True, choices=("baseline", "emix"))
    parser.add_argument("--task", required=True)
    args = parser.parse_args()

    config, spec = _prepare(args.variant, args.task)
    print(
        f"PI0 single-task config: variant={args.variant}, task={args.task}, "
        f"steps={spec['training']['steps']}, output={config['output_dir']}",
        flush=True,
    )
    if args.mode in ("mock", "run"):
        _mock(args.variant, config)
    if args.mode == "run":
        if args.variant == "baseline":
            baseline_runner._run(config, spec)
        else:
            _run_emix(config, spec)


if __name__ == "__main__":
    main()
