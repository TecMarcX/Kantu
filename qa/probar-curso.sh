#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p tmp/informes
source .venv/bin/activate
export PYTHONWARNINGS=ignore
python tools/series.py
python tools/fichas.py --grade "$1" --subject "$2"
python tools/web.py
python qa/curso.py "$1" "$2" | tee "tmp/informes/$1-$2.txt"
