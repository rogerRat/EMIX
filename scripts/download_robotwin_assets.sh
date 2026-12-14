#!/usr/bin/env bash
# Download the RoboTwin assets to the data disk.
set -euo pipefail
project="$(cd "$(dirname "$0")/.." && pwd)"
twin="$project/third_party/RoboTwin"
out="$project/data/robotwin"
mkdir -p "$out"
for name in embodiments objects background_texture; do
  target="$twin/assets/$name"
  if [[ ! -e "$target" && ! -L "$target" ]]; then
    mkdir -p "$out/$name"
    ln -s "$out/$name" "$target"
  elif [[ ! "$target" -ef "$out/$name" ]]; then
    echo "Existing asset directory requires migration: $target" >&2
    exit 1
  fi
done
base=https://hf-mirror.com/datasets/TianxingChen/RoboTwin2.0/resolve/main
for item in "embodiments.zip 219847741" "objects.zip 3737778549" "background_texture.zip 10970687027"; do
  read -r name expected <<< "$item"
  if [[ -f "$out/$name" && $(stat -c %s "$out/$name") -eq $expected ]]; then
    echo "[assets] already downloaded: $name"
  else
    echo "[assets] downloading: $name"
    curl -fL --retry 8 --retry-all-errors --retry-delay 10 --connect-timeout 30 --speed-time 120 --speed-limit 10000 -C - -o "$out/$name.part" "$base/$name"
    actual=$(stat -c %s "$out/$name.part")
    if [[ $actual -ne $expected ]]; then
      echo "[assets] wrong size: $name expected=$expected actual=$actual" >&2
      exit 1
    fi
    mv "$out/$name.part" "$out/$name"
  fi
  name="${name%.zip}"
  echo "[assets] extracting: $name"
  unzip -nq "$out/$name.zip" -d "$out"
  if [[ "$name" == embodiments ]]; then
    (cd "$twin" && python script/update_embodiment_config_path.py)
  fi
done
if [[ ! -f "$out/embodiments/piper/config.yml" || ! -f "$out/objects/objaverse/list.json" || ! -d "$out/background_texture" ]]; then
  echo "[assets] extracted asset structure is incomplete" >&2
  exit 1
fi
printf "ready\n" > "$out/.assets-ready"
echo "[assets] complete"
