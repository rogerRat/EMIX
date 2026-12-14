#!/usr/bin/env python3
"""Prepare and launch the training-only BAAI PI0 EMIX protocol."""

import argparse
import json
import os
import sys
from pathlib import Path

import yaml

from run_pi0_baai_baseline import ROOT, _make_train_config

SPEC = ROOT / "configs/scripts/pi0_baai_emix.yaml"
GENERATED = ROOT / "configs/scripts/pi0_baai_emix/train.yaml"
MANIFEST = ROOT / "data/pi0-baai-emix/manifest.json"
REUSABLE_PAIRS = ROOT / "data/pi05-baai-emix/pooled_pairs.npy"


def prepare(spec):
    config = _make_train_config(spec)
    baseline = yaml.safe_load((ROOT / "configs/scripts/pi0_baai_baseline.yaml").read_text())
    if (spec["training"] != baseline["training"] or
            not set(spec["sources"]["tasks"]).issubset(set(baseline["sources"]["tasks"])) or
            spec["protocol"]["training_seed"] != baseline["protocol"]["training_seed"]):
        raise ValueError("The approved training parameters and task scope must match the PI0 Baseline")
    settings = spec["emix"]
    dataset_root = Path(config["dataset"]["root"])
    repo_ids = config["dataset"]["repo_ids"]
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    pairs_path = MANIFEST.with_name("pooled_pairs.npy")
    if not pairs_path.exists() and REUSABLE_PAIRS.is_file():
        pairs_path.symlink_to(REUSABLE_PAIRS)
        print(f"Reusing pooled EMIX index via symlink: {pairs_path} -> {REUSABLE_PAIRS}", flush=True)
    MANIFEST.write_text(json.dumps({
        "schema_version": 1, "pair_scope": "pooled",
        "dataset_root": str(dataset_root), "repo_ids": repo_ids,
        "beta": settings["mixup"]["beta"],
        "pairs_path": str(pairs_path),
    }, indent=2) + "\n")
    config["policy"]["type"] = "emix_pi0"
    config["emix"] = {
        "index_path": str(MANIFEST),
        "mixup": {**settings["mixup"], "annotation_root": str(dataset_root)},
        "training": {"enabled": True, "training_mode": "mixed",
                     "seed": spec["protocol"]["training_seed"], "scheduler": settings["scheduler"]},
    }
    GENERATED.parent.mkdir(parents=True, exist_ok=True)
    GENERATED.write_text(yaml.safe_dump(config, sort_keys=False))
    print(f"Prepared {GENERATED} for task-agnostic pooled linear Beta(2,2) Mix", flush=True)
    return config


def mock(config):
    from embodied_mixup.policies.train import _build_emix_dataset, _build_train_config
    from embodied_mixup.policies.utils.batch import stack_tensor_list

    parsed = _build_train_config(config, GENERATED)
    if parsed.policy_cfg.type != "emix_pi0" or parsed.peft is not None:
        raise RuntimeError("Expected full-parameter PI0 EMIX training without PEFT")
    if parsed.policy_cfg.mixup_image_mode != "linear" or parsed.policy_cfg.mixup_beta != 2.0:
        raise RuntimeError("Expected default linear image mix with Beta(2, 2)")
    dataset = _build_emix_dataset(parsed)
    torch = __import__("torch")
    torch.manual_seed(0)
    samples = [dataset[0], dataset[1]]
    if set(samples[0]) != set(samples[1]):
        raise ValueError(f"Within-task and cross-task keys differ: {set(samples[0]) ^ set(samples[1])}")
    batch = stack_tensor_list(samples)
    expected_shape = (2, parsed.policy_cfg.chunk_size, 7)
    if tuple(batch["action"].shape) != expected_shape or any(
        tuple(action.shape) != expected_shape for action in batch["emix_actions"]
    ):
        raise ValueError("Unexpected EMIX action shape")
    from lerobot.datasets.utils import dataset_to_policy_features
    from lerobot.configs.types import FeatureType
    from embodied_mixup.policies.train import _build_train_processors, _preprocess_training_batch
    features = dataset_to_policy_features(dataset.metadata.features)
    parsed.policy_cfg.output_features = {key: feature for key, feature in features.items() if feature.type is FeatureType.ACTION}
    parsed.policy_cfg.input_features = {key: feature for key, feature in features.items() if feature.type is not FeatureType.ACTION}
    preprocessor, normalizer = _build_train_processors(parsed.policy_cfg, dataset.metadata.stats)
    processed = _preprocess_training_batch(batch, preprocessor, normalizer)
    for action in processed["emix_actions"]:
        if not torch.isfinite(action).all():
            raise ValueError("Nonfinite normalized EMIX targets")
    print(f"Validated pooled source provenance: {batch['member_ids']}", flush=True)
    print(f"Validated linear Beta(2,2) Mix samples and PI0 preprocessing, action shape={expected_shape}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", required=True, choices=("prepare", "mock", "run"))
    args = parser.parse_args()
    spec = yaml.safe_load(SPEC.read_text())
    output = ROOT / "outputs" / spec["protocol"]["name"]
    if args.mode == "run" and output.exists() and any(output.iterdir()):
        raise RuntimeError(f"Existing EMIX output requires inspection before starting: {output}")
    config = prepare(spec)
    if args.mode in ("mock", "run"):
        mock(config)
    if args.mode == "run":
        from huggingface_hub import hf_hub_download

        hf_hub_download(repo_id=config["policy"]["pretrained_path"], filename="model.safetensors")
        hf_hub_download(repo_id="google/paligemma-3b-pt-224", filename="config.json")
        print(f"Starting PI0 EMIX with {GENERATED}, output={output}", flush=True)
        os.execv(sys.executable, [
            sys.executable, "-u", str(ROOT / "train/train.py"), "--config", str(GENERATED),
            "--seed", str(spec["protocol"]["training_seed"]),
        ])


if __name__ == "__main__":
    main()
