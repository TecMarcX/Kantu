#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
source .venv/bin/activate
nombre="dist/Kantu.apk"
verificar=("--primaria")
case "${1:-}" in
    --prueba) nombre="dist/Kantu-Prueba.apk"; verificar=() ;;
    ""|--primaria) ;;
    --hasta-segundo) verificar=("--hasta-segundo") ;;
    --final) verificar=("--final") ;;
    *) echo "Uso: $0 [--prueba|--primaria|--hasta-segundo|--final]" >&2; exit 2 ;;
esac
mkdir -p tmp dist
python tools/materiales.py
python tools/series.py
python tools/fichas.py
python tools/literatura_pdf.py
python qa/literatura.py
python tools/web.py
tools/build.sh "$nombre"
python qa/apk.py "$nombre" "${verificar[@]}"
