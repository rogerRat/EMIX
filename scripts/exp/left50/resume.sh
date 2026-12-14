#!/usr/bin/env bash
# Resume only native crashes, with bounded retries at any one seed.
set -eu
export PYTHONFAULTHANDLER=1 __GL_SHADER_DISK_CACHE=0
run_batch() {
    local family="$1" code before after failures=0
    local result_dir=outputs/left50/centered-v1
    if [[ -n "$family" ]]; then result_dir+=-retry1; fi
    while :; do
        before=$(find "$result_dir" -name seeds.jsonl -printf '%s\n' | awk '{s+=$1} END {print s+0}')
        code=0
        LEFT50_RETEST_TASK="$family" python -u scripts/experiment.py left50 --mode run || code=$?
        case "$code" in
            0) return 0 ;;
            139|134) ;;
            *) return "$code" ;;
        esac
        after=$(find "$result_dir" -name seeds.jsonl -printf '%s\n' | awk '{s+=$1} END {print s+0}')
        if [[ "$before" == "$after" ]]; then failures=$((failures+1)); else failures=0; fi
        if (( failures >= 3 )); then return "$code"; fi
        echo "Native exit $code; resuming from saved seeds."
    done
}
run_batch adjust_bottle
run_batch ""
