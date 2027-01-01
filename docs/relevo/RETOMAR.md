# Kantu · Retomar 5.º de secundaria

## Avance en `/workspace/yachay`

Se recuperaron y cotejaron los dos ZIP de `avance-5to`. Los 8.026 materiales de ese corte conservan sus huellas. El inventario actual contiene 8.328 recursos, incluidas las 296 locuciones recuperadas y tres videoclases con sus portadas.

Comunicación de 5.º ya tiene 184 fichas y 552 preguntas. Oralidad tiene 60 fichas, Lectura y Literatura 64 y Escritura 60. Se preservaron las fichas 01–48 de cada frente, con el ajuste previsto en la tercera pregunta de la ficha 42 de Escritura. Las notas de cada frente permanecen en `tmp/colegio`, `tmp/admision` y `tmp/universidad`.

Pasó `qa/probar-curso.sh 11 'Comunicación'` con 184 temas abiertos en Chromium, 920 páginas de fichas y 1.213 citas. Pasó también `python qa/narraciones.py --completo` con 675 lecturas y 2.906 dictados. Los tres casos de Lectura con dos localizadores de una misma obra muestran las dos partes en la ficha. El TSV del frente conserva ambas y el catálogo global ofrece un salto directo por obra.

El APK local está en `dist/Kantu-Prueba.apk`, con su huella en `dist/Kantu-Prueba.sha256`. Pasaron la firma v2 y v3, `qa/apk.py dist/Kantu-Prueba.apk --primaria` y `sha256sum -c`. Se verificaron los 8.328 materiales dentro del APK. Durante el armado se detectó un aviso de atributos SVG en la ficha preexistente `g08arv38` de Arte y Cultura. El APK usa la firma local de pruebas. Las comprobaciones del curso usaron Chromium y el APK no se instaló en un dispositivo Android.

El cotejo externo sigue pendiente para 27 páginas de 16 PDF de Oralidad. El proxy devolvió 403 al recuperar los originales. El detalle está en `tmp/colegio/g11coo_qa.log`. Lectura conserva cuatro URL pendientes de revalidación en `tmp/admision/col11/validacion_contenido.log`. Tras aplicar los dominios del borrador, recupera los PDF citados, conserva sus huellas y repite solo el cotejo pendiente. Se continuó con el currículo y las fuentes del respaldo.

Ciencia y Tecnología quedó integrada con 96 fichas, 288 preguntas y dos videoclases. Pasó `qa/probar-curso.sh 11 'Ciencia y Tecnología'` con 480 páginas y 506 citas. Los cuatro bloques cubren indagación, física, seres vivos y diseño tecnológico. La fuente de física y sus referencias cotejadas quedan en `tmp/quinto`; los otros tres frentes conservaron sus generadores y pruebas en sus carpetas de relevo. Se corrigió también el atributo inválido del marco en el SVG preexistente de `g08arv38`.

Ciencias Sociales pasó la prueba integrada con 62 fichas, 186 preguntas, 310 páginas y 326 citas. Incluye Historia del Perú, Historia mundial, Geografía y Economía. Se añadió una videoclase y quedaron registradas las láminas y los tres saltos al lector de Historia del Perú.

Desarrollo Personal, Ciudadanía y Cívica pasó con 48 fichas, 144 preguntas, 240 páginas y 266 citas. Los bloques trabajan identidad, convivencia y participación. Se añadió una videoclase sobre participación accesible y se incorporaron las láminas verificadas contra el catálogo. Sigue Educación para el Trabajo.

Para la entrega de GitHub Releases, hacen falta los cursos restantes y la clave de firma del entorno original. La clave local de pruebas de esta máquina tiene otro certificado. La publicación de la versión 0.0.1 debe conservar las publicaciones previas y permitir actualizar el APK estable.

## Corte original `avance-5to`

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
