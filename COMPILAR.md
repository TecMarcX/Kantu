# Compilar Kantu para Android

El proyecto usa Java para Android y una interfaz HTML, CSS y JavaScript servida desde el propio APK. Durante la compilación se convierten las fichas a PDF y SVG, se agrupan los datos de la aplicación y se empaquetan con las herramientas oficiales del SDK.

## 1. Preparar las herramientas

En Linux se han probado OpenJDK 21, Python 3.12, Node.js 24 y Android SDK 35 con Build Tools 35.0.0. En Debian o Ubuntu instala las fuentes de los paquetes `fonts-dejavu-core` y `fonts-dejavu-extra`. Las pruebas de interfaz requieren Chromium. Para volver a renderizar las videoclases se necesitan Inkscape y FFmpeg.

Instala Android SDK desde [Android Developers](https://developer.android.com/tools). Con `sdkmanager` en el PATH, estos comandos preparan el entorno. Ajusta la ruta si tu SDK está en otra carpeta.

```bash
export KANTU_SDK="$HOME/Android/Sdk"
sdkmanager --sdk_root="$KANTU_SDK" "platform-tools" "platforms;android-35" "build-tools;35.0.0"
git clone https://github.com/TecMarcX/Kantu.git
cd Kantu
git checkout 0.0.1+3
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
npm ci
```

Los scripts también reconocen `ANDROID_HOME` y `ANDROID_SDK_ROOT`. El proyecto genera múltiples archivos temporales. Deja varios GB disponibles en el equipo de desarrollo.

## 2. Reponer los materiales de la edición

El repositorio conserva en `content/materiales.json` la ruta, el tamaño y la huella SHA-256 de cada recurso multimedia de la distribución. Los libros, fotos, publicaciones, cuadernos y videos de gran tamaño viajan en el APK de la versión correspondiente. Los archivos que se descargan bajo demanda en la app se mantienen en sus sitios de origen.

```bash
mkdir -p tmp/origen
curl -fL --retry 3 https://github.com/TecMarcX/Kantu/releases/download/0.0.1%2B3/Kantu.apk -o tmp/origen/Kantu.apk
curl -fL --retry 3 https://github.com/TecMarcX/Kantu/releases/download/0.0.1%2B3/Kantu.sha256 -o tmp/origen/Kantu.sha256
(cd tmp/origen && sha256sum -c Kantu.sha256)
python tools/materiales.py --desde tmp/origen/Kantu.apk
python tools/materiales.py
```

La recuperación lee el APK como un archivo ZIP. Solo copia los materiales que constan en el inventario. Comprueba el tamaño y la huella antes de guardar cada recurso. El código de la aplicación, los índices de navegación y las fichas se vuelven a generar desde las fuentes del proyecto. Para desarrollar sin volver a descargar el APK puedes exportar la colección validada con `python tools/materiales.py --paquete tmp/Materiales.zip` y usar ese ZIP con `--desde`.

## 3. Crear y verificar el APK

```bash
qa/ensamblar.sh --primaria
source qa/android/env.sh
apksigner verify --verbose --print-certs dist/Kantu.apk
aapt dump badging dist/Kantu.apk | head -n 4
(cd dist && sha256sum -c Kantu.sha256)
python tools/cobertura.py dist/Kantu.apk
```

Se crea `dist/Kantu.apk` con identificador `pe.kantu.aprende`. El script crea una clave privada local en `.secrets/` al compilar por primera vez. Guarda una copia privada si vas a distribuir tus propias actualizaciones. Los certificados de compilaciones independientes serán distintos. Android exige el mismo certificado y una versión interna compatible para actualizar una instalación existente. Las huellas del APK que generes serán distintas a las del APK publicado.

`--primaria` comprueba los seis grados completos junto con el resto de recursos disponibles. `--final` exige también la cobertura de secundaria y de cada curso asignado a una carrera. `--prueba` permite validar contenido parcial con otro nombre de archivo. Una compilación de control sigue comprobando la integridad de los PDF, las referencias internas y la estructura de las preguntas.

## 4. Pruebas y edición

```bash
# Ejecutar desde la raíz y con el entorno virtual activo.
python tools/plan.py 6 ma
qa/probar-curso.sh 6 'Matemática'
qa/verificar-interfaz.sh
python qa/tablas.py
python qa/grados.py 1 2 3 4 5 6
```

La primera ejecución de la prueba de interfaz solicita a las instituciones los cuadernillos de las hojas de respuestas que falten en `tmp/colecciones/`. `python qa/cuadernillos.py` permite comprobarlos por separado. Solo se utilizan para probar el lector y no se añaden al APK.

La prueba por curso revisa títulos, claves, PDF, SVG, fuentes y las pantallas de estudio, ficha, caso y evaluación. Las pruebas de interfaz pueden usar el Chromium del sistema. Si no está instalado ejecuta `python -m playwright install chromium`.

- `content/peru/series/` contiene las fichas por grado y curso. La fuente de cada ficha es su JSON o su serie de texto. `tools/series.py` reúne estos datos en `ampliacion.json`.
- `tools/fichas.py` genera las hojas A4 y esquemas. `tools/web.py` integra el catálogo, los íconos y los estilos. `tools/build.sh` crea la aplicación y la firma.
- `android/` contiene el visor de PDF, la reproducción de video, el acceso a documentos y la integración de voz. `web/app/` y `web/styles/` reúnen la interfaz, las evaluaciones y el progreso.
- Los guiones están en `content/peru/guiones/`. Después de generar los gráficos puedes convertir los guiones de texto con `python tools/guiones.py` y crear los videos con `node tools/videos.cjs --force`. La edición del contenido multimedia da lugar a un inventario nuevo.
- `python tools/materiales.py --inventariar` está reservado para preparar un nuevo conjunto revisado de recursos. Si quieres reproducir una versión publicada, conserva el inventario de su etiqueta.
- `tmp/`, `out/`, `dist/` y `.secrets/` son carpetas locales. Los APK y sus sumas se adjuntan a la versión en GitHub. Las claves de firma y las credenciales permanecen fuera del repositorio.

## Crear audios si cambias las frases del curso de Inglés

El inventario de cada edición ya contiene los audios en `voces/`. Para editar las locuciones, genera primero el catálogo local con `python tools/web.py`. En un entorno Python aparte instala `piper-tts==1.4.2`, `onnxruntime`, `numpy` y `soundfile==0.13.1`. El generador editorial usa el fonetizador de Piper y ejecuta el modelo de Kokoro en CPU.

Guarda [model_quantized.onnx](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/1939ad2a8e416c0acfeecc08a694d14ef25f2231/onnx/model_quantized.onnx), [af_heart.bin](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/1939ad2a8e416c0acfeecc08a694d14ef25f2231/voices/af_heart.bin) y [config.json del modelo original](https://huggingface.co/hexgrad/Kokoro-82M/resolve/main/config.json) en una carpeta de trabajo. Renombra este último archivo a `voz.json`. El script coteja las tres huellas SHA-256 antes de sintetizar.

Ejecuta `python tools/locuciones.py --modelo RUTA_DE_LA_CARPETA` en el entorno de audio. Cada expresión escrita corresponde a una clave estable. El script conserva los audios que ya existen. Al terminar, vuelve al entorno de compilación y ejecuta `python tools/web.py` y `python qa/locuciones.py --completo`. Si se retiran o reemplazan frases, comprueba también que no queden audios sin referencia antes de preparar el inventario.

## Preparar las lecturas y los dictados en castellano

Los audios de práctica en castellano están en `escucha/`. Si cambia el texto de una lectura o el criterio para elegir oraciones, usa el mismo entorno de audio, el modelo y el vocabulario de la sección anterior. Guarda la voz [ef_dora.bin](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/1939ad2a8e416c0acfeecc08a694d14ef25f2231/voices/ef_dora.bin) en la carpeta del modelo. El motor de edición requiere Node para usar la misma selección de oraciones que la aplicación.

1. En el entorno de compilación, crea el guion con `python tools/voz_castellana.py --guion tmp/guion.json`.
2. En el entorno de audio, ejecuta `python tools/voz_castellana.py --desde tmp/guion.json --modelo RUTA_DE_LA_CARPETA`. Se omiten las pistas que ya existen. Si retiraste oraciones, aparta de `out/assets/escucha/` las pistas cuyas claves ya no figuren en el guion.
3. En el entorno de compilación, ejecuta `python tools/voz_castellana.py --publicar`. Esta orden comprueba que estén todas las pistas del guion vigente y actualiza `content/peru/narraciones.json`. Termina con `python tools/web.py`, `python qa/narraciones.py --completo` y `python tools/materiales.py --inventariar`.
