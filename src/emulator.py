import subprocess

import adbutils


class Emulator:
    host: str
    port: int
    device: adbutils.AdbDevice

    def __init__(self, 
                 host: str, 
                 port: int):
        self.host = host
        self.port = port

        serial = self.serial()

        client = adbutils.AdbClient()
        client.connect(host, port)

        device = client.device(serial=serial)

        if device is None:
            raise RuntimeError(f"Не удалось подключиться к {serial}!")

        self.device = device

        if self.device.shell("getprop sys.boot_completed").strip() != "1":
            raise RuntimeError(f"Не удалось загрузить устройство {serial}!")

    def install_apk(self, 
                    apk_path: str) -> None:
        """Установить APK по пути (локальный файл)."""
        self.device.install(apk_path)


    def shell(self, 
              command: str) -> str:
        """Выполнить shell-команду на устройстве."""
        return self.device.shell(command)


    def _serial_for_emu(self) -> str:
        """Сериал для 'adb emu geo fix': у локального AVD в adb devices часто 'emulator-5554'."""
        if self.host in ("127.0.0.1", "localhost") and self.port == 5555:
            return "emulator-5554"
        return self.serial()

    def emu_geo_fix(self, 
                    longitude: float, 
                    latitude: float) -> str:
        """
        Установить mock GPS координаты (работает на официальном эмуляторе Android Studio).
        На Redroid/реальном устройстве может не сработать — тогда нужен mock location app.
        """

        result = subprocess.run(
            ["adb", "-s", self._serial_for_emu(), "emu", "geo", "fix", str(longitude), str(latitude)],
            capture_output=True,
            text=True,
            timeout=5,
        )

        if result.returncode not in (0, 1):
            print(f"Ошибка: {result.stderr}")
        
        return result.stdout

    def pm_grant(self,
                 package: str,
                 permission: str):
        return self.shell(f"pm grant {package} {permission}")

    def serial(self):
        return f'{self.host}:{self.port}'
