#!/bin/bash
set -e  # Прерывать выполнение при ошибке

echo "🚀 Начинаем установку Android эмулятора для Pixel 7..."

# 1. Установка зависимостей
echo "📦 Устанавливаем необходимые пакеты..."
sudo apt update
sudo apt install -y openjdk-17-jdk wget unzip cpu-checker

# 2. Проверка KVM
echo "🔍 Проверяем поддержку виртуализации (KVM)..."
if kvm-ok | grep -q "KVM acceleration can be used"; then
    echo "✅ KVM доступен, эмулятор будет работать быстро."
else
    echo "⚠️ KVM не доступен. Эмулятор будет работать медленно. Проверьте включение виртуализации в BIOS."
fi

# 3. Создание структуры папок для Android SDK
SDK_ROOT="$HOME/Android/Sdk"
CMDLINE_TOOLS_DIR="$SDK_ROOT/cmdline-tools/latest"
echo "📁 Создаём директорию Android SDK: $SDK_ROOT"
mkdir -p "$CMDLINE_TOOLS_DIR"

# 4. Скачивание Command Line Tools
TOOLS_URL="https://dl.google.com/android/repository/commandlinetools-linux-14742923_latest.zip"
TOOLS_ZIP="/tmp/commandlinetools.zip"
echo "🌐 Скачиваем Command Line Tools с $TOOLS_URL"
wget -O "$TOOLS_ZIP" "$TOOLS_URL"

# 5. Распаковка
echo "📂 Распаковываем инструменты..."
unzip -q "$TOOLS_ZIP" -d /tmp/cmdline-tools
mv /tmp/cmdline-tools/cmdline-tools/* "$CMDLINE_TOOLS_DIR/"
rm -rf /tmp/cmdline-tools "$TOOLS_ZIP"

# 6. Прописываем переменные окружения в .bashrc (если их ещё нет)
if ! grep -q "ANDROID_HOME" ~/.bashrc; then
    echo "🔧 Добавляем переменные окружения в ~/.bashrc"
    {
        echo ""
        echo "# Android SDK"
        echo "export ANDROID_HOME=\"\$HOME/Android/Sdk\""
        echo "export PATH=\"\$PATH:\$ANDROID_HOME/cmdline-tools/latest/bin\""
        echo "export PATH=\"\$PATH:\$ANDROID_HOME/platform-tools\""
        echo "export PATH=\"\$PATH:\$ANDROID_HOME/emulator\""
    } >> ~/.bashrc
    source ~/.bashrc
    echo "⚡ Переменные окружения добавлены."
else
    echo "✅ Переменные окружения уже есть в .bashrc"
fi

# Экспортируем для текущей сессии
export ANDROID_HOME="$HOME/Android/Sdk"
export PATH="$PATH:$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator"

# 7. Принятие лицензий
echo "📜 Принимаем лицензии SDK..."
yes | sdkmanager --licenses > /dev/null

# 8. Установка необходимых компонентов
echo "📲 Устанавливаем platform-tools, platform android-34, system image и emulator..."
sdkmanager "platform-tools" "platforms;android-34" "system-images;android-34;google_apis;x86_64" "emulator"

# 9. Создание AVD для Pixel 7
echo "📱 Создаём виртуальное устройство Pixel 7 (имя: pixel_7_api34)..."
avdmanager create avd -n pixel_7_api34 -k "system-images;android-34;google_apis;x86_64" --device "pixel_7"

echo "✅ Установка завершена!"