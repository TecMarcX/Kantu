#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
source .venv/bin/activate
nombre="dist/Kantu.apk"
verificar=("--final")
case "${1:-}" in
    --prueba) nombre="dist/Kantu-Prueba.apk"; verificar=() ;;
    --primaria) nombre="dist/Kantu.apk"; verificar=("--primaria") ;;
    ""|--final) ;;
    *) echo "Uso: $0 [--prueba|--primaria|--final]" >&2; exit 2 ;;
esac
mkdir -p tmp dist
python tools/materiales.py
python tools/series.py
python tools/fichas.py
python tools/web.py
tools/build.sh "$nombre"
python qa/apk.py "$nombre" "${verificar[@]}"
