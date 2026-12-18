#!/usr/bin/env bash
set -euo pipefail

BETIK_DIZINI="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
exec /usr/bin/python3 "$BETIK_DIZINI/sitl_ucus_sunucusu.py" "$@"
