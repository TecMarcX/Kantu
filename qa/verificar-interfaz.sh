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
printf '%s\n' ampliacion escritura escucha indice fragmentos lecturas autores lectura_admision repaso_admision retomar comprension videos universidad inicios espanol_peru oral idiomas frases dictado dictado_ingles locuciones narraciones evaluacion banco directorio consulta ahorro porcentajes puesto afiche hoja hoja_avanzada taller_datos alimentos funciones prototipo informe glosario semana cronologia ruta repaso publicaciones laminas_por_grado planillas beca27 fracciones canjes estante biblioteca lupa cuadernos taller | xargs -P 3 -n 1 bash -c 'probar_interfaz_kantu "$1"' verificacion
