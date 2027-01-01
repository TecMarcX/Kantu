# Créditos y procedencia

Kantu Perú es un proyecto educativo independiente, sin fines comerciales. La aplicación identifica la procedencia de los materiales mediante los créditos de cada ficha y las referencias de la biblioteca. Una publicación accesible desde una institución conserva sus propias condiciones de uso. La disponibilidad de un enlace no otorga permiso para redistribuir la obra.

## Materiales de estudio

- La referencia para los aprendizajes escolares es el [Currículo Nacional de Educación Básica](https://www.minedu.gob.pe/curriculo/) del Ministerio de Educación del Perú. Las competencias se relacionan en [el catálogo escolar](content/colegio/competencias.json). Las fichas, los ejemplos, los retos y el orden por tema constituyen una adaptación para estudiar en Kantu.
- Las lecturas llevan su ficha bibliográfica en [lecturas](content/peru/lecturas.json). Los estudios citan sus referencias en [investigaciones](content/peru/investigaciones.json). Los enlaces y publicaciones del [estante peruano](content/peru/obras/) distinguen los PDF integrados de los que se solicitan al acceder. Los archivos del INEI que llevan permiso de reproducción se incluyen con la atribución respectiva.
- Los exámenes y las claves publicados por sus instituciones conservan su autoría. Están registrados en [referencias de admisión](content/admision/exams.json) y en el estante peruano. Los problemas de práctica y las explicaciones de Kantu son elaboración independiente.
- Los libros de OpenStax, Rice University, tienen información de autoría, edición, URL original y licencia en [el catálogo de libros](content/biblioteca/books.json). Los textos en español se presentan en ediciones para estudio con cubierta independiente, páginas preliminares e índice adaptados. Los libros correspondientes mantienen sus condiciones [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es) o [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es).
- El [atlas](content/peru/atlas.json) identifica al autor o la entidad, el archivo y la licencia de cada imagen de Wikimedia Commons. Se conservan los términos de atribución y de compartir igual donde corresponda. Las [láminas e ilustraciones](content/peru/laminas.json) indican la publicación o el archivo de procedencia y las páginas relacionadas.
- Las fichas y las explicaciones se prepararon con asistencia de inteligencia artificial y verificación de estructura y fuentes. Si hay diferencias con una convocatoria, una norma o una publicación institucional, consulta el documento original actualizado. Se agradecen las correcciones que indiquen el grado, curso, tema, página y fuente.
- La cartilla *Activa los 10 minutos. El poder de cambiar su día* del [Ministerio de Educación del Perú](https://www.gob.pe/institucion/minedu/informes-publicaciones/8398619-activa-los-10-minutos), edición digital de junio de 2026, se incorpora sin cambios con la autorización de reproducción para fines no lucrativos y con atribución de su página 8. [Índice y referencia del material](content/peru/obras/deporte.json).

## Diseño, tipografías e íconos

- [Lucide](https://lucide.dev/) aporta íconos. El aviso de licencia de la dependencia se incorpora al paquete durante la construcción.
- [Twemoji](https://github.com/jdecked/twemoji) aporta pictogramas. Gráficos © Twitter, Inc. y otros autores, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Las fichas ajustan su tamaño y su ubicación.
- [DM Sans](web/fonts/dmsans-OFL.txt), [Plus Jakarta Sans](web/fonts/plusjakartasans-OFL.txt) y [Nunito](web/fonts/nunito-OFL.txt) se distribuyen con sus avisos SIL Open Font License. Para los signos y las fórmulas de las fichas se usan las fuentes [DejaVu](https://dejavu-fonts.github.io/).
- Los criterios de diseño y las referencias de interfaz están en [Diseño](DISENO.md). Las videoclases se producen a partir de [guiones didácticos propios](content/peru/guiones/), gráficos y subtítulos. La narración opcional depende del motor de voz local.

## Pronunciación en el curso de Inglés

- Las frases, los diálogos y el vocabulario de práctica de Kantu se ofrecen con voz sintética. La preparación usa [Kokoro 82M, versión ONNX](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX) con la voz `af_heart`, el [vocabulario del proyecto original](https://huggingface.co/hexgrad/Kokoro-82M) y el fonetizador de [Piper](https://github.com/OHF-Voice/piper1-gpl). La ficha del modelo de voz declara licencia Apache 2.0.
- El APK incluye las locuciones generadas en formato Ogg Vorbis. El modelo y las herramientas de generación se usan en la preparación editorial. Las voces sintéticas pueden interpretar de distintas maneras un nombre propio, una cifra o una palabra aislada. En Ajustes se puede elegir una voz local de Android para el curso.

## Escucha y dictado en castellano

- Las lecturas de práctica y sus oraciones para dictado se grabaron con la voz sintética `ef_dora` de [Kokoro 82M](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX), con el mismo modelo y las mismas herramientas que el curso de Inglés. La preparación de la pronunciación usa español latinoamericano. Algunos nombres y cifras pueden sonar distintos al habla local.
- El audio de práctica está disponible sin conexión. La lectura de otros textos y la opción de usar la voz del equipo dependen de las voces instaladas en Android.
