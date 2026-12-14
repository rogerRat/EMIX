#!/usr/bin/env bash
# Prepare only the RoboTwin assets used by the fixed-background ten-task evaluation.
set -euo pipefail
out=/root/EMIX/third_party/RoboTwin/assets
base=https://hf-mirror.com/datasets/TianxingChen/RoboTwin2.0/resolve/main
for item in "embodiments.zip 219847741" "objects.zip 3737778549"; do
  read -r name expected <<< "$item"
  if [[ -f "$out/$name" && $(stat -c %s "$out/$name") -eq $expected ]]; then
    echo "[assets] already downloaded: $name"
    continue
  fi
  echo "[assets] downloading: $name"
  curl -fsSL --retry 8 --retry-all-errors --retry-delay 10 --connect-timeout 30 --speed-time 120 --speed-limit 10000 -C - -o "$out/$name.part" "$base/$name"
  actual=$(stat -c %s "$out/$name.part")
  if [[ $actual -ne $expected ]]; then
    echo "[assets] wrong size: $name expected=$expected actual=$actual" >&2
    exit 1
  fi
  mv "$out/$name.part" "$out/$name"
done
for name in embodiments objects; do
  echo "[assets] extracting: $name"
  unzip -o -q "$out/$name.zip" -d "$out"
done
mkdir -p "$out/background_texture"
cd /root/EMIX/third_party/RoboTwin
/root/miniconda3/bin/python scripts/update_embodiment_config_path.py
if [[ ! -f "$out/embodiments/piper/config.yml" || ! -d "$out/objects" ]]; then
  echo "[assets] extracted asset structure is incomplete" >&2
  exit 1
fi
printf "ready\n" > "$out/.assets-ready"
echo "[assets] complete"
