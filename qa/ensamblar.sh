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
    *) echo "Uso: $0 [--prueba|--primaria|--hasta-segundo|--final] [--paralela]" >&2; exit 2 ;;
esac
opciones=()
if [[ $# -gt 1 ]]; then
    if [[ $# -ne 2 || "$2" != --paralela ]]; then
        echo "Uso: $0 [--prueba|--primaria|--hasta-segundo|--final] [--paralela]" >&2
        exit 2
    fi
    opciones=(--paralela)
    nombre="dist/Kantu-Prueba.apk"
fi
mkdir -p tmp dist
python tools/materiales.py
python tools/series.py
python tools/fichas.py
python tools/literatura_pdf.py
python qa/literatura.py
python tools/web.py
tools/build.sh "$nombre" "${opciones[@]}"
python qa/apk.py "$nombre" "${verificar[@]}"
