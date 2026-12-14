#!/usr/bin/env bash
set -euo pipefail
project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_root"
mkdir -p logs/pi05-baai-emix-eval
exec 9>logs/pi05-baai-emix-eval/runner.lock
flock -n 9 || { echo 'An EMIX evaluation pipeline is already running' >&2; exit 1; }
export PYTHONUNBUFFERED=1
export PYTHONPATH="$project_root${PYTHONPATH:+:$PYTHONPATH}"
export HF_HOME=/root/autodl-tmp/hf-cache
export HF_HUB_OFFLINE=1
set +e
/root/autodl-tmp/conda-envs/emix/bin/python -u scripts/experiment.py pi05-baai-emix-eval --mode run 2>&1 | tee logs/pi05-baai-emix-eval/runner.log
result=${PIPESTATUS[0]}
set -e
printf '%s\n' "$result" > logs/pi05-baai-emix-eval/runner.exit
exit "$result"
