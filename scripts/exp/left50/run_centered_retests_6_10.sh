#!/usr/bin/env bash
set -eo pipefail

ROOT=/home/user/Projects/EMIX
cd "$ROOT"
TMUX_BIN="$ROOT/scripts/temp/runtime/usr/bin/tmux"
TMUX_LIB="$ROOT/scripts/temp/runtime/usr/lib/x86_64-linux-gnu"
export LD_LIBRARY_PATH="$TMUX_LIB${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

log() {
    printf '%s-[left50-center-retests-6-10]-[%s]-[%s]\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$1" "$2"
}

SECONDS=0
log start "tasks=place_shoe,press_stapler,put_object_cabinet,rotate_qrcode,stack_bowls_three"
log wait "waiting for the Place Object Basket retry5 session to exit"
LAST_HEARTBEAT=$(date +%s)
while "$TMUX_BIN" has-session -t left50-place-object-basket-retest 2>/dev/null; do
    sleep 60
    NOW=$(date +%s)
    if (( NOW - LAST_HEARTBEAT >= 1800 )); then
        log heartbeat "retry5 remains active; retry6-10 stay queued"
        LAST_HEARTBEAT=$NOW
    fi
done

source /home/user/anaconda3/etc/profile.d/conda.sh
conda activate emix-twin
export PYTHONUNBUFFERED=1
export VK_ICD_FILENAMES=/etc/vulkan/icd.d/nvidia_icd.json
export PYTHONPATH="$ROOT/third_party/RoboTwin${PYTHONPATH:+:$PYTHONPATH}"
mkdir -p logs
log resume "completing any remaining base-batch tasks serially"
bash scripts/exp/left50/resume.sh

tasks=(place_shoe press_stapler put_object_cabinet rotate_qrcode stack_bowls_three)
numbers=(6 7 8 9 10)
for index in "${!tasks[@]}"; do
    task="${tasks[$index]}"
    number="${numbers[$index]}"
    batch_root="outputs/left50/centered-v1-retry${number}"
    mkdir -p "$batch_root"
    log run "task=${task} seeds=0-99 batch=centered-v1-retry${number}"
    LEFT50_RETEST_TASK="$task" LEFT50_RETEST_NUMBER="$number" \
        python -u scripts/exp/left50/pilot.py --mode run
    : > "$batch_root/.complete"
    log task_complete "task=${task} elapsed_min=$((SECONDS / 60))"
done
log complete "retry6-10 finished elapsed_min=$((SECONDS / 60))"
