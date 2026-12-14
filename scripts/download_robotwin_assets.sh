#!/usr/bin/env bash
# Download the RoboTwin assets to the data disk.
set -euo pipefail
out=/root/EMIX/third_party/RoboTwin/assets
base=https://hf-mirror.com/datasets/TianxingChen/RoboTwin2.0/resolve/main
for item in "embodiments.zip 219847741" "objects.zip 3737778549" "background_texture.zip 10970687027"; do
  read -r name expected <<< "$item"
  if [[ -f "$out/$name" && $(stat -c %s "$out/$name") -eq $expected ]]; then
    echo "[assets] already downloaded: $name"
    continue
  fi
  echo "[assets] downloading: $name"
  curl -fL --retry 8 --retry-all-errors --retry-delay 10 --connect-timeout 30 --speed-time 120 --speed-limit 10000 -C - -o "$out/$name.part" "$base/$name"
  actual=$(stat -c %s "$out/$name.part")
  if [[ $actual -ne $expected ]]; then
    echo "[assets] wrong size: $name expected=$expected actual=$actual" >&2
    exit 1
  fi
  mv "$out/$name.part" "$out/$name"
done
for name in embodiments objects background_texture; do
  echo "[assets] extracting: $name"
  unzip -o -q "$out/$name.zip" -d "$out"
done
if [[ ! -f "$out/embodiments/piper/config.yml" || ! -d "$out/objects" || ! -d "$out/background_texture" ]]; then
  echo "[assets] extracted asset structure is incomplete" >&2
  exit 1
fi
printf "ready\n" > "$out/.assets-ready"
echo "[assets] complete"
