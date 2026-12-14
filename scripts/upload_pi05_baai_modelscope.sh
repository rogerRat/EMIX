#!/usr/bin/env bash
# Upload all BAAI PI0.5 checkpoints to ModelScope.
set -uo pipefail
project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_root" || exit 1
PYTHONPATH="$project_root" /tmp/emix-env/bin/python -u scripts/upload_pi05_baai_modelscope.py
result=$?
printf "%s\n" "$result" > job-logs/modelscope-upload.exit
printf "[finish] exit=%s utc=%s\n" "$result" "$(date -u +%FT%TZ)"
exit "$result"
