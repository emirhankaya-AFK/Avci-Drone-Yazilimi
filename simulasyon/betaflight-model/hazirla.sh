#!/usr/bin/env bash
set -euo pipefail
MODEL_DIZINI="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if [[ $# -ne 1 ]]; then
  echo 'Kullanım: bash hazirla.sh /Betaflight/kaynak/klasoru' >&2
  exit 2
fi
BETAFLIGHT_KLASORU="$1"
if [[ ! -d "$BETAFLIGHT_KLASORU/.git" ]]; then
  git clone --depth 1 --branch 2026.12.2 https://github.com/betaflight/betaflight-app.git "$BETAFLIGHT_KLASORU"
fi
python3 "$MODEL_DIZINI/uygula.py" "$BETAFLIGHT_KLASORU"
cd "$BETAFLIGHT_KLASORU"
npm ci --ignore-scripts --no-audit --no-fund
npm run build
