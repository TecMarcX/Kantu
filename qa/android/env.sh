# Ajusta KANTU_SDK si usas el SDK de Android Studio.
export PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
if [[ -n "${KANTU_SDK:-}" ]];then
    export ANDROID_HOME="$KANTU_SDK"
elif [[ -f "$PROJECT_ROOT/.toolchain/platforms/android-35/android.jar" ]];then
    export ANDROID_HOME="$PROJECT_ROOT/.toolchain"
else
    export ANDROID_HOME="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-$HOME/Android/Sdk}}"
fi
export ANDROID_SDK_ROOT="$ANDROID_HOME"
if [[ "$ANDROID_HOME" = "$PROJECT_ROOT/.toolchain" ]];then
    export ANDROID_USER_HOME="$ANDROID_HOME/user" ANDROID_AVD_HOME="$ANDROID_HOME/user/avd"
fi
export KANTU_PLATAFORMA="$ANDROID_HOME/platforms/android-35"
export KANTU_HERRAMIENTAS="$ANDROID_HOME/build-tools/${KANTU_BUILD_TOOLS:-35.0.0}"
export PATH="$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$KANTU_HERRAMIENTAS:$PATH"
