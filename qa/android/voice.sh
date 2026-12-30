#!/bin/bash
# Herramienta local de QA. No se empaqueta, no se distribuye y solo se ejecuta en el emulador efímero.
set -euo pipefail
cd "$(dirname "$0")/../.."
source qa/android/env.sh
[ "$(adb -e shell getprop ro.kernel.qemu | tr -d '\r')" = 1 ]
if [[ "${1:-}" == borrar ]]; then
 adb -e shell settings delete secure tts_default_synth >/dev/null
 adb -e uninstall pe.kantu.audiotest
 exit
fi
[ "$(adb -e shell settings get secure tts_default_synth | tr -d '\r')" = null ]
D=tmp/voice
V=qa/android/voice
JAR="$ANDROID_HOME/android-35/android.jar"
mkdir -p "$D"
aapt2 compile --dir "$V/res" -o "$D/res.zip"
aapt2 link -I "$JAR" --manifest "$V/AndroidManifest.xml" -o "$D/voice.apk" "$D/res.zip"
java -m jdk.compiler/com.sun.tools.javac.Main -encoding UTF-8 -g:none -source 8 -target 8 -bootclasspath "$JAR" -d "$D" "$V/Motor.java"
d8 --min-api 26 --lib "$JAR" --output "$D" "$D/pe/kantu/audiotest/Motor.class"
python3 -c "from zipfile import *; z=ZipFile('$D/voice.apk','a'); z.write('$D/classes.dex','classes.dex'); z.close()"
if [ ! -e "$D/probe.p12" ];then keytool -genkeypair -alias test -keystore "$D/probe.p12" -storepass localtest -dname 'CN=Temporal' -validity 10 -keyalg RSA 2>/dev/null;fi
apksigner sign --ks "$D/probe.p12" --ks-pass pass:localtest "$D/voice.apk"
adb -e install -r "$D/voice.apk"
adb -e shell settings put secure tts_default_synth pe.kantu.audiotest
adb -e shell settings get secure tts_default_synth
