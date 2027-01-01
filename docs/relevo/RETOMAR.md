# Kantu · Retomar 5.º de secundaria

Corte del 1 de enero de 2027. El desarrollo está en pausa. [Descargar los archivos del avance](https://github.com/TecMarcX/Kantu/releases/tag/avance-5to) · [Prompt para copiar](https://github.com/TecMarcX/Kantu/releases/download/avance-5to/Prompt.txt).

## Cómo continuar

Si ya existe el proyecto con sus borradores en el espacio de trabajo, conserva el directorio y revisa los cambios antes de escribir. En el espacio original está en `/workspace/yachay`. Comprueba las sesiones y evita duplicar agentes. Si abres otro espacio, usa estos pasos en un directorio vacío.

1. Descarga `Kantu-avance-5to.zip`, `Kantu-Materiales.zip` y `SHA256SUMS.txt` de la publicación. En Linux comprueba las copias con `sha256sum -c SHA256SUMS.txt --ignore-missing`.
2. Extrae solo `Kantu-avance-5to.zip` en una carpeta nueva, por ejemplo `yachay`. Entra en ella. El ZIP de avance contiene también los borradores y sus guías en `tmp`. El ZIP automático de código fuente de GitHub contiene únicamente el proyecto integrado.
3. Prepara Python y Node según el primer apartado de `COMPILAR.md`, omitiendo los pasos de clonar y cambiar de versión. Activa el entorno virtual y ejecuta `python tools/materiales.py --desde ../Kantu-Materiales.zip`. Debe verificar 8 026 recursos. Los PDF externos de consulta permanecen en sus fuentes originales.

## Punto de partida

Primaria completa, de 1.º a 4.º de secundaria validados por curso y Matemática de 5.º terminada con 284 temas. En total hay 12 658 temas escolares integrados. Admisión tiene 2 676 preguntas, 33 universidades y 130 documentos. Universidad tiene 31 carreras y 556 lecciones. Las 101 obras de lectura incluyen 303 preguntas con pasajes de consulta.

En Comunicación de 5.º, grado interno 11, hay **144 fichas en borrador**. Revisa la última ficha de cada bloque antes de empezar la 49. Distribuye el trabajo entre tres agentes.

| Bloque | Avance | Nota de trabajo |
| --- | --- | --- |
| Oralidad | 48 de 60 | `tmp/colegio/RETOMAR-g11coo.md` |
| Lectura y literatura | 48 de 64 | `tmp/admision/RETOMAR-g11col.md` |
| Escritura | 48 de 60 | `tmp/universidad/RETOMAR-g11coe.md` |

La coordinación integra gráficos, láminas, pasajes, videos y los 296 audios ya generados. El cotejo de voz quedó en 290 de 296. Consulta `tmp/retomar-tecnico.md` cuando haga falta. Lee `METODO.md` y `tmp/nuevo_curso.md`. Usa el currículo del Minedu como referencia y fuentes peruanas. Kantu es una app independiente. Mantén el español peruano, con inglés solo en su curso, ejercicios resueltos y láminas reales donde correspondan.

Ejecuta `qa/probar-curso.sh 11 'Comunicación'` y resuelve los fallos antes de pasar al siguiente curso. Continúa por `ct, hs, dp, et, in, ar, ef, er, cs, tr`. Para ver el plan de cada curso usa `python tools/plan.py 11 CODIGO`.

Al terminar todos los cursos, prueba y publica un único `Kantu.apk` versión 0.0.1 desde `main` en GitHub Releases y verifica la descarga. La clave privada se conserva fuera de los respaldos. Actualizar la instalación anterior requiere la misma firma. El [APK estable](https://github.com/TecMarcX/Kantu/releases/download/0.0.1%2B3/Kantu.apk) pertenece al corte anterior.
