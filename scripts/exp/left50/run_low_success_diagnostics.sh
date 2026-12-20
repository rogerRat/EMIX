#!/usr/bin/env bash
set -eo pipefail
set +u
if [ -z "$NVCC_PREPEND_FLAGS" ]; then export NVCC_PREPEND_FLAGS=; fi
if [ -z "$NVCC_APPEND_FLAGS" ]; then export NVCC_APPEND_FLAGS=; fi

ROOT=/home/user/Projects/EMIX
cd "$ROOT"

TMUX_LIB="$ROOT/scripts/temp/runtime/usr/lib/x86_64-linux-gnu"
if [ -n "$LD_LIBRARY_PATH" ]; then
    export LD_LIBRARY_PATH="$TMUX_LIB:$LD_LIBRARY_PATH"
else
    export LD_LIBRARY_PATH="$TMUX_LIB"
fi

log() {
    printf '%s-[run_low_success_diagnostics]-[%s]-[%s]\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$1" "$2"
}

run_task() {
    task=$1
    retry=$2
    log start "task=$task seeds=0-99 retry=$retry output=outputs/left50/centered-v1-retry${retry}/$task"
    LEFT50_RETEST_TASK="$task" LEFT50_RETEST_NUMBER="$retry" \
        python -u scripts/exp/left50/pilot.py --mode run
    log complete "task=$task retry=$retry"
}

source /home/user/anaconda3/etc/profile.d/conda.sh
conda activate emix-twin
export PYTHONUNBUFFERED=1
export VK_ICD_FILENAMES=/etc/vulkan/icd.d/nvidia_icd.json
export PYTHONPATH="$ROOT/third_party/RoboTwin:$PYTHONPATH"

log start "serial diagnostic batch; no camera poses or source predicates changed"
run_task place_object_basket 20
run_task place_shoe 20
run_task put_object_cabinet 20
run_task rotate_qrcode 19
run_task stack_bowls_three 20
log end "all diagnostic tasks completed"
