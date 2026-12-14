#!/usr/bin/env python3
"""Upload all BAAI PI0.5 checkpoints to the longRat ModelScope repository.

Last modified: 2026-12-01.
"""
from __future__ import annotations

from pathlib import Path

from modelscope_hub.api import HubApi

REPO = "longRat/emix-pi05-ckpt-base-1130"
ENDPOINT = "https://modelscope.ai"
ROOT = Path(__file__).resolve().parents[1]
TOKEN_FILE = ROOT / "ms_token.txt"
CHECKPOINTS = ROOT / "outputs/pi05-baai-baseline/checkpoints"
STEPS = (10000, 20000, 30000, 40000)


def expected_files(step_dir: Path, step: int) -> dict[str, int]:
    expected = {}
    for path in step_dir.rglob("*"):
        if path.is_file() and not path.is_symlink():
            expected[f"checkpoints/{step:06d}/{path.relative_to(step_dir).as_posix()}"] = path.stat().st_size
    if not expected or any(size <= 0 for size in expected.values()):
        raise RuntimeError(f"Checkpoint {step} has missing or empty files")
    model = step_dir / "pretrained_model/model.safetensors"
    state = step_dir / "training_state/training_step.json"
    if not model.is_file() or model.stat().st_size < 1_000_000_000 or not state.is_file():
        raise RuntimeError(f"Checkpoint {step} is incomplete")
    return expected


def remote_files(api: HubApi) -> dict[str, int]:
    return {item.path.lstrip("/"): item.size for item in api.list_repo_files(REPO, "model", recursive=True) if item.type in ("file", "blob")}


def main() -> None:
    token = TOKEN_FILE.read_text(encoding="utf-8").strip()
    if not token:
        raise RuntimeError("ModelScope token file is empty")
    api = HubApi(token=token, endpoint=ENDPOINT)
    username = api.whoami().username
    if username != "longRat":
        raise RuntimeError(f"Expected longRat account, got {username}")
    local = {}
    for step in STEPS:
        directory = CHECKPOINTS / f"{step:06d}"
        local[step] = expected_files(directory, step)
    if not api.repo_exists(REPO, "model"):
        print(f"Creating {ENDPOINT}/models/{REPO}", flush=True)
        api.create_repo(REPO, "model")
    for step in STEPS:
        current = remote_files(api)
        expected = local[step]
        if all(current.get(name) == size for name, size in expected.items()):
            print(f"Checkpoint {step:06d}: already verified ({len(expected)} files)", flush=True)
            continue
        print(f"Checkpoint {step:06d}: uploading {len(expected)} files", flush=True)
        api.upload_folder(
            REPO, "model", CHECKPOINTS / f"{step:06d}",
            path_in_repo=f"checkpoints/{step:06d}",
            commit_message=f"Upload PI0.5 checkpoint {step:06d}",
            max_workers=1,
            disable_tqdm=True,
        )
        current = remote_files(api)
        missing = {name: size for name, size in expected.items() if current.get(name) != size}
        if missing:
            raise RuntimeError(f"Checkpoint {step:06d} upload verification failed: {missing}")
        print(f"Checkpoint {step:06d}: verified ({len(expected)} files)", flush=True)
    current = remote_files(api)
    expected = {name: size for files in local.values() for name, size in files.items()}
    missing = {name: size for name, size in expected.items() if current.get(name) != size}
    if missing:
        raise RuntimeError(f"Final verification failed: {missing}")
    print(f"COMPLETE {ENDPOINT}/models/{REPO} files={len(expected)} bytes={sum(expected.values())}", flush=True)


if __name__ == "__main__":
    main()
