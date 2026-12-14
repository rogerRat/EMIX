#!/usr/bin/env bash
# Bootstrap training-only PI0 (baseline / emix / all) in a BAAI scheduled GPU container.
set -uo pipefail

project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
archive=${EMIX_ENV_ARCHIVE:-/share/project/emix-zylong/emix-env.tar}
protocol=${1:-pi0-baai-single-task-suite}

run_one() {
  local target_protocol="$1"
  local env_root=/tmp/emix-env
  local log_dir="${EMIX_JOB_LOG_DIR:-$project_root/logs/$target_protocol}"
  mkdir -p "$log_dir" || return 1
  local run_id
  run_id="$(date -u +%Y%m%dT%H%M%SZ)-$$"
  local log_file="$log_dir/$target_protocol-$run_id.log"
  local status_file="$log_dir/$target_protocol-$run_id.exit"
  ln -sfn "$(basename "$log_file")" "$log_dir/latest.log"

  (
    set -Eeuo pipefail
    exec 9>"$project_root/logs/.${target_protocol}.lock"
    flock -n 9 || { echo "An $target_protocol task is already running" >&2; exit 1; }
    trap 'rc=$?; printf "[error] line=%s exit=%s\n" "$LINENO" "$rc" >&2' ERR
    printf "[start] run=%s utc=%s host=%s uid=%s\n" "$run_id" "$(date -u +%FT%TZ)" "$(hostname)" "$(id -u)"
    printf "[paths] project=%s archive=%s env=%s\n" "$project_root" "$archive" "$env_root"

    if [[ -z "${HF_TOKEN:-}" ]]; then
      local token_file="$project_root/hf_token.txt"
      if [[ ! -r "$token_file" ]]; then
        echo "Missing readable Hugging Face token file: $token_file" >&2
        exit 1
      fi
      HF_TOKEN="$(tr -d '\r\n' < "$token_file")"
      if [[ -z "$HF_TOKEN" ]]; then
        echo "Hugging Face token file is empty: $token_file" >&2
        exit 1
      fi
      export HF_TOKEN
      echo "[auth] HF_TOKEN loaded from project file"
    fi

    if [[ ! -f "$env_root/.emix-ready" ]]; then
      if [[ ! -f "$archive" ]]; then
        echo "Missing training environment archive: $archive" >&2
        exit 1
      fi
      rm -rf "$env_root"
      mkdir -p "$env_root"
      echo "[setup] unpacking training environment"
      tar -xf "$archive" -C "$env_root"
      PATH="$env_root/bin:$PATH" "$env_root/bin/conda-unpack"
      touch "$env_root/.emix-ready"
    fi

    echo "[setup] linking bundled FFmpeg libraries"
    "$env_root/bin/python" - <<'PYFFMPEG'
from pathlib import Path
import sys

root = Path(sys.prefix)
lib_dir = root / "lib"
av_dir = root / f"lib/python{sys.version_info.major}.{sys.version_info.minor}/site-packages/av.libs"
if not av_dir.is_dir():
    raise RuntimeError(f"Missing bundled PyAV FFmpeg library directory: {av_dir}")
for name, major in (
    ("libavutil", 59), ("libavcodec", 61), ("libavformat", 61),
    ("libavdevice", 61), ("libavfilter", 10), ("libswscale", 8),
    ("libswresample", 5),
):
    matches = list(av_dir.glob(f"{name}-*.so.{major}.*"))
    if len(matches) != 1:
        raise RuntimeError(f"Expected one bundled {name} library, found: {matches}")
    link = lib_dir / f"{name}.so.{major}"
    if link.is_symlink():
        link.unlink()
    elif link.exists():
        raise RuntimeError(f"Refusing to replace existing FFmpeg library: {link}")
    link.symlink_to(matches[0])
print("[setup] FFmpeg libraries linked", flush=True)
PYFFMPEG
    export LD_LIBRARY_PATH="$env_root/lib:$env_root/lib/python3.10/site-packages/av.libs:$env_root/lib/python3.10/site-packages/torch/lib:${LD_LIBRARY_PATH:-}"
    "$env_root/bin/python" - <<'PYGPU'
import os
import torch
from torchcodec.decoders import VideoDecoder

print("[setup] TorchCodec ready", flush=True)
print(f"[gpu] CUDA_VISIBLE_DEVICES={os.environ.get('CUDA_VISIBLE_DEVICES', '<unset>')}", flush=True)
print(f"[gpu] torch={torch.__version__} built_cuda={torch.version.cuda} device_count={torch.cuda.device_count()}", flush=True)
if not torch.cuda.is_available():
    raise RuntimeError("No CUDA GPU is visible.")
properties = torch.cuda.get_device_properties(0)
print(f"[gpu] {properties.name}, {properties.total_memory / 1024**3:.1f} GiB", flush=True)
PYGPU

    export PYTHONPATH="$project_root${PYTHONPATH:+:$PYTHONPATH}"
    export HF_HOME="${HF_HOME:-$project_root/data/hf-cache}"
    export HF_ENDPOINT="${HF_ENDPOINT:-https://hf-mirror.com}"
    export HF_HUB_DOWNLOAD_TIMEOUT="${HF_HUB_DOWNLOAD_TIMEOUT:-90}"
    cd "$project_root"
    echo "[train] starting $target_protocol"
    "$env_root/bin/python" -u scripts/experiment.py "$target_protocol" --mode "${EMIX_MODE:-run}"
    if [[ "${EMIX_MODE:-run}" == run ]]; then
      if [[ "$target_protocol" == pi0-baai-single-task-suite ]]; then
        test -f "$project_root/outputs/pi0-baai-single-task-suite/.complete"
      else
        test -s "$project_root/outputs/$target_protocol/checkpoints/last/pretrained_model/model.safetensors"
        touch "$project_root/outputs/$target_protocol/.complete"
      fi
    fi
  ) 2>&1 | tee "$log_file"
  local pipeline_status=("${PIPESTATUS[@]}")
  local result=${pipeline_status[0]}
  if [[ ${pipeline_status[1]} -ne 0 && $result -eq 0 ]]; then
    result=${pipeline_status[1]}
  fi
  printf "[finish] run=%s exit=%s utc=%s log=%s\n" "$run_id" "$result" "$(date -u +%FT%TZ)" "$log_file" | tee -a "$log_file"
  printf "%s\n" "$result" > "$status_file"
  return "$result"
}

case "$protocol" in
  pi0-baai-baseline|pi0-baai-emix)
    run_one "$protocol"
    ;;
  pi0-baai-all)
    run_one pi0-baai-baseline && run_one pi0-baai-emix
    ;;
  pi0-baai-single-task-suite)
    run_one pi0-baai-single-task-suite
    ;;
  *)
    echo "Unsupported training protocol: $protocol" >&2
    exit 2
    ;;
esac
