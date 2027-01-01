# Kantu

App para aprender muchas más cosas gratis.

**Kantu Perú** reúne Colegio, Admisión y Universidad en una sola aplicación para Android. La interfaz está en español del Perú. Los estudiantes pueden practicar sin crear una cuenta.

[Descargar la edición estable anterior (Kantu.apk)](https://github.com/TecMarcX/Kantu/releases/download/0.0.1%2B3/Kantu.apk) · [Ver la versión 0.0.1](https://github.com/TecMarcX/Kantu/releases/tag/0.0.1%2B3) · [Temas y preguntas por grado](COBERTURA.md) · [Cómo compilar](COMPILAR.md)

## Contenido de la rama principal

- **Quinto de secundaria** ya reúne los 12 cursos, con 958 fichas y 2874 ejercicios. El total de Colegio es de 13 332 fichas.
- **Admisión** cuenta con 3140 preguntas en 19 materias, entre ellas 150 de Inglés opcional. El directorio incluye 105 universidades del listado de SUNEDU del 25 de agosto de 2026, además de dos escuelas de posgrado en una lista separada. Hay 186 documentos de 42 instituciones. Las 16 configuraciones de simulacro con distribución documentada corresponden a seis universidades. Consulta las convocatorias oficiales para comprobar cambios.
- **Universidad** ofrece 31 rutas de carrera y 52 cursos de 20 temas cada uno. Las 1040 fichas reúnen 3120 ejercicios con pistas y soluciones, además de casos resueltos y fuentes para profundizar.

Consulta la [guía de compilación](COMPILAR.md) para crear una instalación de prueba independiente. Las capturas y la descripción que siguen corresponden al APK anterior `0.0.1+3`. El [relevo histórico](docs/relevo/RETOMAR.md) conserva los pasos y respaldos del avance de quinto.

<p align="center">
  <img src="docs/colegio.png" width="23%" alt="Inicio de Colegio y selección de grado">
  <img src="docs/actividad.png" width="23%" alt="Actividad interactiva de Matemática">
  <img src="docs/admision.png" width="23%" alt="Simulacros y fuentes en Admisión">
  <img src="docs/universidad.png" width="23%" alt="Carreras, cursos y libros de Universidad">
</p>

## Qué incluye la edición 0.0.1+3

- **Colegio.** Esta edición desarrolla los seis grados de primaria. Elige el nivel, el grado, el curso y luego el tema. En primaria, puedes activar Inglés o Castellano de apoyo dentro de los cursos opcionales del grado. En 1.º de secundaria se ampliaron Matemática, Comunicación, Ciencia y Tecnología, Ciencias Sociales, Desarrollo Personal, Ciudadanía y Cívica, y Educación para el Trabajo. El resto de 1.º y los 32 temas iniciales de 2.º son un avance.
- **Lecturas.** La biblioteca incluye 101 lecturas con PDF, entre ellas *Paco Yunque*, *Trilce* y *Aves sin nido*. También da acceso a 15 bibliotecas y repositorios en línea.
- **Admisión.** Hay perfiles universitarios, un banco original con soluciones, simulacros configurables y acceso a exámenes publicados por las instituciones. Los documentos oficiales y las prácticas de Kantu se señalan por separado. Las fechas, modalidades y ponderaciones vigentes deben consultarse en cada convocatoria.
- **Universidad.** Encuentra rutas orientativas de carreras, cursos, casos desarrollados y libros abiertos en español. Los ciclos son sugeridos y la cobertura cambia de una carrera a otra.
- **Estudio personal.** Las prácticas permiten marcar alternativas, resolver cálculos y completar respuestas. Puedes pedir pistas, revisar errores, retomar una prueba y guardar un informe escolar en PDF. La meta semanal organiza el repaso del curso elegido y registra los temas resueltos sin pistas. El glosario propone rondas de vocabulario y ejemplos en contexto. Las propuestas para estudiar con IA son instrucciones que decides copiar y usar en otro servicio.

La selección y el orden de los temas son una propuesta educativa propia basada en las competencias y los desempeños del [Currículo Nacional](https://www.minedu.gob.pe/curriculo/) y del [programa curricular de primaria](https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf). Kantu es un proyecto independiente. Sus fichas y explicaciones se elaboraron con ayuda de IA y conviene contrastarlas con los documentos enlazados y con un docente.

## Instalar y estudiar

1. Descarga `Kantu.apk` desde los archivos de la [versión publicada](https://github.com/TecMarcX/Kantu/releases/tag/0.0.1%2B3). El código fuente comprimido que ofrece GitHub es para desarrollo.
2. Usa Android 8.0 o superior y reserva espacio tanto para la descarga como para la instalación. Es preferible contar con Android System WebView actualizado. Si el teléfono pide autorización, permite instalar desde la aplicación que usaste para abrir el APK y retira ese permiso al terminar.
3. En **Colegio**, abre un tema y alterna entre la explicación, la ficha y el caso resuelto. En **Práctica** puedes ensayar antes de una prueba. En **Mi avance** encontrarás el informe por grado y tus repasos.

Las fichas, ejercicios, gráficos, atlas, videoclases y libros incluidos se abren sin conexión. Los videos llevan texto en pantalla. La lectura de voz y los dictados dependen del motor y de las voces instaladas en el dispositivo. Para usarlos sin conexión, elige una voz local compatible en los ajustes de Android.

En **Biblioteca** se distingue el material incluido del que se abre o se descarga de su institución de origen. Una lámina se identifica por su publicación, autoría o entidad y páginas. Las caras y los recortables solo se enlazan cuando existen en la fuente. Los esquemas didácticos de Kantu se presentan por separado.

## Privacidad y créditos

El historial, las respuestas, los escritos y las notas se conservan localmente. Las descargas solicitadas, los enlaces externos y las voces que usen servicios en línea pueden requerir internet. La aplicación no necesita registrarse en un servidor de Kantu. Desinstalarla o borrar sus datos elimina el progreso local. Puedes guardar tus informes y apuntes antes de hacerlo.

Se trata de una edición educativa sin fines comerciales. Las fuentes y licencias se consultan en **Mi avance → Ajustes → Fuentes y créditos** y en cada recurso. Para conocer las condiciones de reutilización, revisa [Créditos y procedencia](CREDITOS.md).

## Trabajar con el proyecto

- [Compilación, verificación y firma](COMPILAR.md)
- [Cómo se redactan y revisan las fichas](METODO.md)
- [Diseño de la aplicación](DISENO.md)
- [Recuento de material del APK](COBERTURA.md)
