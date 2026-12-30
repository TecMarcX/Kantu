#!/bin/bash
set -eu
source "$(dirname "$0")/env.sh"
cd "$PROJECT_ROOT"
avd="$ANDROID_AVD_HOME/Prueba.avd"
mkdir -p "$avd" "$ANDROID_HOME/platforms" "$ANDROID_HOME/build-tools"
ln -sfn "$ANDROID_HOME/android-35" "$ANDROID_HOME/platforms/android-35"
ln -sfn "$ANDROID_HOME/android-15" "$ANDROID_HOME/build-tools/35.0.0"
cat > "$ANDROID_AVD_HOME/Prueba.ini" <<EOF
avd.ini.encoding=UTF-8
path=$avd
target=android-30
EOF
cat > "$avd/config.ini" <<'EOF'
AvdId=Prueba
avd.ini.displayname=Prueba
abi.type=x86_64
hw.cpu.arch=x86_64
hw.cpu.ncore=2
hw.keyboard=yes
hw.ramSize=2048
hw.gpu.enabled=yes
hw.gpu.mode=swiftshader_indirect
hw.lcd.width=720
hw.lcd.height=1440
hw.lcd.density=300
hw.initialOrientation=Portrait
hw.camera.back=none
hw.camera.front=none
hw.audioInput=no
hw.audioOutput=no
hw.mainKeys=no
hw.dPad=no
hw.trackBall=no
hw.accelerometer=yes
hw.sensors.orientation=yes
hw.sensors.proximity=no
hw.gps=yes
showDeviceFrame=no
disk.dataPartition.size=5G
vm.heapSize=320
image.sysdir.1=system-images/android-30/default/x86_64/
tag.id=default
tag.display=Default
runtime.network.speed=full
skin.dynamic=yes
skin.name=720x1440
skin.path=720x1440
EOF
adb start-server
export ANDROID_I_WANT_MY_TCG=yes
exec emulator -avd Prueba -no-window -no-audio -no-boot-anim -gpu swiftshader_indirect -no-snapshot -accel off -cores 2 -memory 2048 -no-metrics "$@"
