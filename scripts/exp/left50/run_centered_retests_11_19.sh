#!/usr/bin/env bash
set -eo pipefail

ROOT=/home/user/Projects/EMIX
cd "$ROOT"
TMUX_BIN="$ROOT/scripts/temp/runtime/usr/bin/tmux"
TMUX_LIB="$ROOT/scripts/temp/runtime/usr/lib/x86_64-linux-gnu"
export LD_LIBRARY_PATH="$TMUX_LIB${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
START_EPOCH=$(date +%s)

log() {
    printf '%s-[left50-center-retests-11-19]-[%s]-[%s]\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$1" "$2"
}

log start "tasks=hanging_mug,move_stapler_pad,place_fan,place_object_basket,place_shoe,press_stapler,put_object_cabinet,rotate_qrcode,stack_bowls_three"
source /home/user/anaconda3/etc/profile.d/conda.sh
conda activate emix-twin
export PYTHONUNBUFFERED=1
export VK_ICD_FILENAMES=/etc/vulkan/icd.d/nvidia_icd.json
export PYTHONPATH="$ROOT/third_party/RoboTwin${PYTHONPATH:+:$PYTHONPATH}"
mkdir -p logs
log resume "checking the completed base queue"
bash scripts/exp/left50/resume.sh

tasks=(hanging_mug move_stapler_pad place_fan place_object_basket place_shoe press_stapler put_object_cabinet rotate_qrcode stack_bowls_three)
numbers=(11 12 13 14 15 16 17 18 19)
for index in "${!tasks[@]}"; do
    task="${tasks[$index]}"
    number="${numbers[$index]}"
    batch_root="outputs/left50/centered-v1-retry${number}"
    mkdir -p "$batch_root"
    log run "task=${task} seeds=0-99 batch=centered-v1-retry${number}"
    LEFT50_RETEST_TASK="$task" LEFT50_RETEST_NUMBER="$number" \
        python -u scripts/exp/left50/pilot.py --mode run
    : > "$batch_root/.complete"
    ELAPSED_SECONDS=$(( $(date +%s) - START_EPOCH ))
    log task_complete "task=${task} elapsed_min=$((ELAPSED_SECONDS / 60))"
done
ELAPSED_SECONDS=$(( $(date +%s) - START_EPOCH ))
log complete "retry11-19 finished elapsed_min=$((ELAPSED_SECONDS / 60))"
