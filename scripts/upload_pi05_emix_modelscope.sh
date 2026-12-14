#!/usr/bin/env bash
set -euo pipefail
project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_root"
mkdir -p logs/modelscope-emix-1207
exec 9>logs/modelscope-emix-1207/upload.lock
flock -n 9 || { echo "An upload is already running" >&2; exit 1; }
python_bin=${EMIX_PYTHON:-/tmp/emix-env/bin/python}
export PYTHONPATH="$project_root${PYTHONPATH:+:$PYTHONPATH}"
set +e
"$python_bin" -u scripts/upload_pi05_emix_modelscope.py 2>&1 | tee logs/modelscope-emix-1207/upload.log
result=${PIPESTATUS[0]}
set -e
printf '%s\n' "$result" > logs/modelscope-emix-1207/upload.exit
if [[ "$result" -eq 0 ]]; then
    touch logs/modelscope-emix-1207/.complete
fi
exit "$result"
