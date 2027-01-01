# Kantu · Relevo de quinto de secundaria

**Estado actual de `main`.** Los 12 cursos de quinto están integrados y verificados, con 958 fichas y 2874 preguntas. Los bancos definitivos se encuentran en `content/peru/series/`. Para compilar sigue [COMPILAR.md](../../COMPILAR.md) desde esta rama. El inventario vigente contiene 8594 materiales, incluidos los dos suplementos de esta carpeta. El procedimiento siguiente corresponde al corte histórico y solo es necesario para recuperar borradores antiguos.

## Archivo del relevo

El proyecto quedó listo para continuar en `TecMarcX/Kantu`, rama y etiqueta `avance-5to-relevo`. Lee [las reglas del repositorio](../../AGENTS.md) y [la pauta editorial](../../METODO.md). Mantén el español peruano y da avances breves.

## Punto exacto de continuación

| Curso | Fichas integradas | Preguntas | Estado |
| --- | ---: | ---: | --- |
| Matemática | 284 | 852 | Conservada del corte `avance-5to`. |
| Comunicación | 184 | 552 | Curso verificado. Incluye las 296 locuciones recuperadas. |
| Ciencia y Tecnología | 96 | 288 | Curso verificado con 480 páginas y 506 citas. |
| Ciencias Sociales | 62 | 186 | Curso verificado. Los saltos al lector pasaron la prueba de 195 vínculos. |
| Desarrollo Personal, Ciudadanía y Cívica | 48 | 144 | Curso verificado con los bancos definitivos, 240 páginas y 266 citas. |

Hay **674 fichas y 2.022 preguntas integradas en quinto**. Los demás grados, Admisión y Universidad se conservaron. El inventario vigente incluye 8.336 materiales, de los cuales 8.026 ya estaban en el respaldo original.

**Retoma Educación para el Trabajo en `g11ett13`.** Usa la página digital 201 del programa curricular. Los tres frentes dejaron este corte.

| Bloque | Avance | Relevo |
| --- | --- | --- |
| `g11etc` · propuesta de valor | 16 fichas y 48 ejercicios. Pasaron el corrector, los SVG y 80 páginas PDF. | `tmp/colegio/RETOMAR-g11etc.md` |
| `g11ete` · evaluación | 16 fichas y 48 ejercicios. Pasaron el corrector, los SVG y 80 páginas PDF. | `tmp/admision/ete11/RETOMAR.md` |
| `g11ett` · procesos y trabajo en equipo | 12 de 16 fichas escritas. Pasaron 36 ejercicios en la verificación parcial. Quedan las fichas 13–16 y la salida final. | `tmp/universidad/RETOMAR-g11ett.md` |

Los bancos terminados de los dos primeros bloques están en `tmp/quinto/et/series`. El módulo de evaluación está en `tmp/quinto/et/tools` y el registro de rutas de figuras en `tmp/quinto/et/figures.patch`. La autoría de `g11ett` sigue en `tmp/universidad/g11ett.txt`. Completa rotación de funciones, retroalimentación y resolución de conflictos. Emite `g11ett.json` y el módulo `procesos_secundaria_cinco.py` con `taller11(codigo)`. Integra los dos bancos terminados, aplica las rutas al catálogo y agrega solo las láminas y localizadores cotejados. El guion `tmp/quinto/video-et.txt` está listo para asociar a una ficha apropiada cuando se cierre el curso.

Ejecuta `qa/probar-curso.sh 11 'Educación para el Trabajo'`. Registra el resultado del curso reunido. Luego avanza en este orden.

| Curso | Código | Páginas digitales del programa curricular en `tmp/malla/ocr` |
| --- | --- | --- |
| Inglés | `in` | 136, 141 y 146 |
| Arte y Cultura | `ar` | 84 y 89 |
| Educación Física | `ef` | 67, 72 y 77 |
| Educación Religiosa | `er` | 208 y 213 |
| Castellano como segunda lengua | `cs` | 117, 122 y 127 |
| Competencias transversales | `tr` | 219 y 226 |

## Recuperar los archivos

Si ya tienes `/workspace/yachay`, conserva esa copia y revisa sus cambios. En un espacio nuevo, clona la rama del relevo en un directorio vacío. Los dos ZIP nuevos están en [descargas](descargas) junto con sus huellas. El ZIP de borradores repone `tmp` y conserva los archivos locales que tengan cambios. El ZIP de materiales nuevos complementa el material original sin duplicarlo.

```bash
git clone --branch avance-5to-relevo --single-branch https://github.com/TecMarcX/Kantu.git /workspace/yachay
cd /workspace/yachay
mkdir -p /workspace/scratch/kantu-base
gh release download avance-5to --repo TecMarcX/Kantu --dir /workspace/scratch/kantu-base --pattern Kantu-Materiales.zip --skip-existing
python3 docs/relevo/recuperar.py /workspace/scratch/kantu-base/Kantu-Materiales.zip
bash tmp/preparar-nube.sh
source .venv/bin/activate
export KANTU_SDK="$PWD/.toolchain"
source qa/android/env.sh
```

La recuperación comprueba las huellas de ambos ZIP del relevo y la del ZIP original. Verifica los **8.336 materiales** contra `content/materiales.json`. El instalador prepara Python 3.12, Node, SDK 35 y Build Tools 35.0.0. Si usas otra máquina, comprueba Java 21, Chromium y las fuentes DejaVu antes de probar los cursos. El [corte anterior](https://github.com/TecMarcX/Kantu/releases/tag/avance-5to) conserva además el ZIP original de código y borradores.

## Audio, videos y comprobaciones

- Las pistas existentes se conservan por huella. Los archivos de locución y el cotejo están en el inventario y en `tmp/escuchar`. El publicador de voz castellana recompone el catálogo a partir de los textos del curso y de las pistas.
- Para audios nuevos, el emisor de `tmp/quinto/voz/emitir.py` fue probado en inglés y castellano. Usa los perfiles de voz que ya emplea Kantu. Desde la raíz, instala `piper-tts==1.4.2` y `soundfile==0.14.0` en la venv. Descarga los archivos oficiales que verifica el emisor con el comando siguiente. Genera solo las pistas nuevas. Para castellano ejecuta también `python tools/voz_castellana.py --publicar`. Prueba `qa/locuciones.py --completo` y `qa/narraciones.py --completo` según el curso.
- Al añadir videoclases, conserva la numeración de `content/peru/guiones/sec11.txt`, actualiza `temas_videos.tsv` y usa el generador sin `--force`. Actualiza el inventario después de integrar recursos. Sigue [COMPILAR.md](../../COMPILAR.md) para los pasos completos.
- Los cotejos de fuentes externas con 403 quedaron registrados en las notas de cada bloque. Pronabec también requiere acceso para la prueba de cuadernillos. La navegación de los cursos se comprobó con Chromium. La instalación nativa de una compilación actual quedó por validar.

```bash
source .venv/bin/activate
python -m pip install 'piper-tts==1.4.2' 'soundfile==0.14.0'
gh release download model-files-v1.0 --repo thewh1teagle/kokoro-onnx --dir tmp/quinto/voz --pattern kokoro-v1.0.int8.onnx --pattern voices-v1.0.bin --skip-existing
python tmp/quinto/voz/emitir.py en
```

## Entrega final

Completa y prueba todos los cursos de quinto. Ejecuta `qa/ensamblar.sh --final` y `qa/verificar-interfaz.sh`. Revisa el inventario y que `Kantu.apk` pese menos de 2 GiB. Conserva `versionName` 0.0.1 y elige un `versionCode` superior al de la edición estable al preparar su actualización. El flujo [.github/workflows/adjuntar.yml](../../.github/workflows/adjuntar.yml) verifica la firma original y recibe un APK ya firmado. Recupera la firma desde el entorno autorizado y conserva la clave fuera del respaldo. La compilación de desarrollo de este entorno utilizó otra identidad de firma.

Una vez verificado el paquete final, publica **Kantu.apk** y su **Kantu.sha256** en GitHub Releases desde la revisión final de `main`. Conserva las publicaciones anteriores. Comprueba que el archivo se pueda descargar, que su SHA-256 coincida y que tenga el certificado de la edición estable. El [APK estable disponible](https://github.com/TecMarcX/Kantu/releases/download/0.0.1%2B3/Kantu.apk) corresponde al corte anterior.
