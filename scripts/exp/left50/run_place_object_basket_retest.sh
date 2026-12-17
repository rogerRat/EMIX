#!/usr/bin/env bash
set -eo pipefail

ROOT=/home/user/Projects/EMIX
cd "$ROOT"
TMUX_BIN="$ROOT/scripts/temp/runtime/usr/bin/tmux"
TMUX_LIB="$ROOT/scripts/temp/runtime/usr/lib/x86_64-linux-gnu"
export LD_LIBRARY_PATH="$TMUX_LIB${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

log() {
    printf '%s-[left50-place-object-basket-retest]-[%s]-[%s]\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$1" "$2"
}

SECONDS=0
log start "task=place_object_basket seeds=0-99 output=outputs/left50/centered-v1-retry5/place_object_basket"
log wait "waiting for the Place Fan retest to exit"
LAST_HEARTBEAT=$(date +%s)
while "$TMUX_BIN" has-session -t left50-place-fan-retest 2>/dev/null; do
    sleep 60
    NOW=$(date +%s)
    if (( NOW - LAST_HEARTBEAT >= 1800 )); then
        log heartbeat "Place Fan queue still active; Object Basket remains queued"
        LAST_HEARTBEAT=$NOW
    fi
done

source /home/user/anaconda3/etc/profile.d/conda.sh
conda activate emix-twin
export PYTHONUNBUFFERED=1
export VK_ICD_FILENAMES=/etc/vulkan/icd.d/nvidia_icd.json
export PYTHONPATH="$ROOT/third_party/RoboTwin${PYTHONPATH:+:$PYTHONPATH}"
mkdir -p logs outputs/left50/centered-v1-retry5
log resume "completing any remaining base-batch tasks serially"
bash scripts/exp/left50/resume.sh
log run "task=place_object_basket seed_range=0-99 batch=centered-v1-retry5"
LEFT50_RETEST_TASK=place_object_basket LEFT50_RETEST_NUMBER=5 \
    python -u scripts/exp/left50/pilot.py --mode run
: > outputs/left50/centered-v1-retry5/.complete
log complete "place_object_basket retest finished elapsed_min=$((SECONDS / 60))"
