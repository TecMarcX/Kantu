#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
source .venv/bin/activate
name="dist/Kantu-Peru.apk"
verify=()
if [ "$@" = "--prueba" ]; then name="dist/Kantu-Prueba.apk"
else verify=("--final")
fi
python tools/series.py
python tools/fichas.py
python tools/web.py
tools/build.sh "$name"
python qa/apk.py "$name" "${verify[@]}"

