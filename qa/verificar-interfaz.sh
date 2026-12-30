#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
source .venv/bin/activate
mkdir -p tmp/interfaz
python qa/cuadernillos.py
node qa/cantidades.cjs
function probar_interfaz_kantu(){
 local nombre="$1"
 if python "qa/$nombre.py" >"tmp/interfaz/$nombre.log" 2>&1; then
  echo "Verificado $nombre"
 else
  echo "Falla en $nombre"
  tail -12 "tmp/interfaz/$nombre.log"
  return 1
 fi
}
export -f probar_interfaz_kantu
printf '%s\n' escritura escucha indice fragmentos lecturas universidad espanol_peru oral idiomas dictado evaluacion consulta ahorro porcentajes informe glosario semana cronologia ruta repaso publicaciones planillas fracciones canjes estante biblioteca lupa cuadernos taller | xargs -P 3 -n 1 bash -c 'probar_interfaz_kantu "$1"' verificacion
