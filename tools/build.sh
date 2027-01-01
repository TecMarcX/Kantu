#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
source qa/android/env.sh
JAR="$KANTU_PLATAFORMA/android.jar"
for archivo in "$JAR" "$KANTU_HERRAMIENTAS/core-lambda-stubs.jar";do
  if [[ ! -f "$archivo" ]];then echo "Falta $archivo. Revisa SDK 35 y Build Tools en README.md." >&2;exit 1;fi
done
BUILD="$PWD/out/build"
DEST="${1:-dist/Kantu.apk}"
export LC_ALL=C.UTF-8
if [[ $# -gt 2 || $# -eq 2 && "${2:-}" != --paralela ]]; then
    echo "Uso: $0 [ruta-del-APK] [--paralela]" >&2
    exit 2
fi
mkdir -p "$BUILD" "$(dirname "$DEST")"
firma=.secrets
manifest=android/AndroidManifest.xml
opciones=()
if [[ "${2:-}" == --paralela ]]; then
    # La instalación con otra firma conserva separados los datos de la edición estable.
    firma=.secrets/prueba
    manifest="$BUILD/AndroidManifest.xml"
    opciones=(--rename-manifest-package pe.kantu.aprende.prueba)
    python3 - "$manifest" <<'PY'
from xml.etree import ElementTree as ET
import sys
ns='http://schemas.android.com/apk/res/android'
ET.register_namespace('android',ns)
doc=ET.parse('android/AndroidManifest.xml')
for elemento,clave in ((doc.getroot(),'versionName'),(doc.find('application'),'label')):
    atributo='{'+ns+'}'+clave
    sufijo='-prueba' if clave=='versionName' else ' (prueba)'
    elemento.set(atributo,elemento.attrib[atributo]+sufijo)
doc.write(sys.argv[1],encoding='utf-8',xml_declaration=True)
PY
fi
rm -rf -- "$BUILD/generated" "$BUILD/classes" "$BUILD/dex"
mkdir -p "$BUILD"/{generated,classes,dex}
aapt2 compile --dir android/res -o "$BUILD/res.zip"
aapt2 link --manifest "$manifest" "${opciones[@]}" --min-sdk-version 26 --target-sdk-version 35 -I "$JAR" --java "$BUILD/generated" -o "$BUILD/base.apk" "$BUILD/res.zip"
java -m jdk.compiler/com.sun.tools.javac.Main -g:none -encoding UTF-8 -source 8 -target 8 -bootclasspath "$KANTU_HERRAMIENTAS/core-lambda-stubs.jar:$JAR" -d "$BUILD/classes" $(find android/src "$BUILD/generated" -name '*.java')
d8 --min-api 26 --release --lib "$JAR" --output "$BUILD/dex" $(find "$BUILD/classes" -name '*.class')
python3 - "$BUILD" <<'PY'
import zipfile,sys,os
from pathlib import Path
b=Path(sys.argv[1])
mode=os.environ.get('KANTU_TEST','')
assets=b.parent/'assets'
assert (assets/'index.html').exists()
stored={'.jpg','.png','.webp','.mp4','.pdf','.ogg','.woff2'}
with zipfile.ZipFile(b/'base.apk','a') as z:
 for f in (b/'dex').glob('*.dex'):z.write(f,f.name,zipfile.ZIP_DEFLATED)
 for f in sorted(assets.rglob('*')):
  if not f.is_file() or f.name.startswith('.'):continue
  if mode and f.suffix in {'.jpg','.png','.mp4','.pdf'} and f.stat().st_size>2500000 and f.name not in ['portadas.png','b564.pdf','v01.mp4']:continue
  z.write(f,'assets/'+str(f.relative_to(assets)),zipfile.ZIP_STORED if f.suffix in stored else zipfile.ZIP_DEFLATED)
PY
zipalign -P 16 -f 4 "$BUILD/base.apk" "$BUILD/aligned.apk"
umask 077
mkdir -p "$firma"
if [ ! -f "$firma/kantu.p12" ]; then
    python3 -c 'import secrets; print(secrets.token_urlsafe(32))' > "$firma/key.pass"
    keytool -genkeypair -keystore "$firma/kantu.p12" -storetype PKCS12 -alias kantu -dname 'CN=Kantu Peru, OU=Educacion independiente, C=PE' -keyalg RSA -keysize 3072 -validity 10000 -storepass:file "$firma/key.pass" -noprompt
fi
apksigner sign --ks "$firma/kantu.p12" --ks-pass file:"$firma/key.pass" --ks-key-alias kantu --v1-signing-enabled true --v2-signing-enabled true --v3-signing-enabled true --v4-signing-enabled false --out "$DEST" "$BUILD/aligned.apk"
chmod 644 "$DEST"
zipalign -c -P 16 4 "$DEST"
apksigner verify --verbose --print-certs "$DEST" | head -14
aapt dump badging "$DEST" >"$BUILD/datos-apk.txt"
if [[ "${2:-}" == --paralela ]]; then
    grep -qF "package: name='pe.kantu.aprende.prueba'" "$BUILD/datos-apk.txt"
    grep -qF "launchable-activity: name='pe.kantu.aprende.MainActivity'" "$BUILD/datos-apk.txt"
fi
grep -E '^(package|sdkVersion|targetSdkVersion|application-label:|launchable-activity|uses-permission)' "$BUILD/datos-apk.txt"
ls -lh "$DEST"
