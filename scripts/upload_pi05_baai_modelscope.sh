#!/usr/bin/env bash
# Upload all BAAI PI0.5 checkpoints to ModelScope.
set -uo pipefail
cd /home/zylong/EMIX || exit 1
PYTHONPATH=/home/zylong/EMIX /tmp/emix-env/bin/python -u scripts/upload_pi05_baai_modelscope.py
result=$?
printf "%s\n" "$result" > job-logs/modelscope-upload.exit
printf "[finish] exit=%s utc=%s\n" "$result" "$(date -u +%FT%TZ)"
exit "$result"
