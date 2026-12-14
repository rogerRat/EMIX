#!/usr/bin/env bash
# Download one PI0.5 checkpoint from ModelScope without optimizer state.
set -euo pipefail
step=${1:?Usage: download_pi05_checkpoints.sh STEP}
case "$step" in
  010000|020000|030000|040000) ;;
  *) echo "Unsupported checkpoint step: $step" >&2; exit 2 ;;
esac
base="https://modelscope.ai/models/longRat/emix-pi05-ckpt-base-1130/resolve/master/checkpoints/$step/pretrained_model"
out="/root/EMIX/outputs/pi05-baai-baseline/checkpoints/$step/pretrained_model"
mkdir -p "$out"
for item in "model.safetensors 7473096344" "config.json 2181" "dataset_stats.json 6248" "train_config.json 946"; do
  read -r name expected <<< "$item"
  if [[ -f "$out/$name" && $(stat -c %s "$out/$name") -eq $expected ]]; then
    echo "[download] already complete: $step/$name"
    continue
  fi
  echo "[download] starting: $step/$name"
  curl -fL --retry 8 --retry-all-errors --retry-delay 10 --connect-timeout 30 --speed-time 120 --speed-limit 10000 -C - -o "$out/$name.part" "$base/$name"
  actual=$(stat -c %s "$out/$name.part")
  if [[ $actual -ne $expected ]]; then
    echo "[download] wrong size: $step/$name expected=$expected actual=$actual" >&2
    exit 1
  fi
  mv "$out/$name.part" "$out/$name"
  echo "[download] complete: $step/$name bytes=$actual"
done
printf 'ready\n' > "$out/.download-complete"
echo "[download] checkpoint $step complete"
