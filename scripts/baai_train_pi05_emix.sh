#!/usr/bin/env bash
set -euo pipefail
exec bash "$(dirname "$0")/baai_train_pi05.sh" pi05-baai-emix
