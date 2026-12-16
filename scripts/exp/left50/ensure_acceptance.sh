#!/usr/bin/env bash
set -euo pipefail

ROOT=/home/user/Projects/EMIX
cd "$ROOT"
STAMP=$(date '+%Y-%m-%d %H:%M:%S')
TMUX_BIN="$ROOT/scripts/temp/runtime/usr/bin/tmux"
TMUX_LIB="$ROOT/scripts/temp/runtime/usr/lib/x86_64-linux-gnu"
BATCH="$ROOT/outputs/left50/centered-v1"
COMPLETED=$(find "$BATCH" -mindepth 2 -maxdepth 2 -type f -name .complete 2>/dev/null | wc -l | tr -d ' ')

log() {
    printf '%s-[left50-supervisor]-[hourly-check]-[%s]\n' "$STAMP" "$*"
}

if [[ -f "$BATCH/.complete" ]]; then
    log "batch complete; completed_tasks=${COMPLETED}/41"
    CURRENT_CRONTAB=$(crontab -l 2>/dev/null || true)
    UPDATED_CRONTAB=$(printf '%s\n' "$CURRENT_CRONTAB" | sed '\|/home/user/Projects/EMIX/scripts/exp/left50/ensure_acceptance.sh|d')
    if [[ "$UPDATED_CRONTAB" != "$CURRENT_CRONTAB" ]]; then
        printf '%s\n' "$UPDATED_CRONTAB" | crontab -
        log "hourly schedule removed after batch completion"
    fi
    exit 0
fi

export LD_LIBRARY_PATH="$TMUX_LIB${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
if "$TMUX_BIN" has-session -t left50-accept 2>/dev/null; then
    log "runner active in tmux; completed_tasks=${COMPLETED}/41; no action"
    exit 0
fi

if pgrep -f '[/]scripts/experiment.py left50 --mode run|[/]scripts/exp/left50/pilot.py --mode run' >/dev/null 2>&1; then
    log "runner active outside managed tmux; completed_tasks=${COMPLETED}/41; no duplicate launch"
    exit 0
fi

"$TMUX_BIN" new-session -d -s left50-accept -c "$ROOT" \
    "bash -lc 'source /home/user/anaconda3/etc/profile.d/conda.sh && conda activate emix-twin && export PYTHONUNBUFFERED=1 && bash scripts/exp/left50/resume.sh >> logs/left50-resume.log 2>&1'"
if "$TMUX_BIN" has-session -t left50-accept 2>/dev/null; then
    log "runner submitted; session=left50-accept; completed_tasks=${COMPLETED}/41; detached"
else
    log "runner submission failed; session=left50-accept; completed_tasks=${COMPLETED}/41"
    exit 1
fi
