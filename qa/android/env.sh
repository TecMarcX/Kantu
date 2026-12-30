export PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
export ANDROID_HOME="$PROJECT_ROOT/.toolchain" ANDROID_SDK_ROOT="$PROJECT_ROOT/.toolchain"
export ANDROID_USER_HOME="$ANDROID_HOME/user" ANDROID_AVD_HOME="$ANDROID_HOME/user/avd"
export PATH="$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$ANDROID_HOME/android-15:$PATH"
