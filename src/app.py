#!/usr/bin/env python3

from config import Config
from constants import CONFIG_FILE_PATH
from emulator import Emulator
from pacer import Pacer
from route import Route, select_path, select_template
from utils import download_apk_if_needed


def main() -> None:
    config = Config(CONFIG_FILE_PATH)

    apk_path = download_apk_if_needed(config)

    print("Подключение к эмулятору...")
    emulator = Emulator(config.host(),
                        config.port())
    print("Эмулятор готов.")

    print("Установка и запуск Pacer...")
    emulator.install_apk(apk_path)
    emulator.pm_grant('cc.pacer.androidapp', 'android.permission.ACTIVITY_RECOGNITION')
    emulator.pm_grant('cc.pacer.androidapp', 'android.permission.POST_NOTIFICATIONS')
    emulator.pm_grant('cc.pacer.androidapp', 'android.permission.ACCESS_FINE_LOCATION')
    emulator.pm_grant('cc.pacer.androidapp', 'android.permission.ACCESS_COARSE_LOCATION')
    emulator.pm_grant('cc.pacer.androidapp', 'android.permission.ACCESS_BACKGROUND_LOCATION')

    pacer = Pacer.open(emulator)
    print("Вход в аккаунт...")
    pacer.login(config.email(), config.password())
    print("Генерация маршрута...")

    route = None
    for selector, loader in [(select_path, Route.load_from_path), (select_template, Route.load_from_template)]:
        path = selector(config)

        if len(path) == 0:
            continue

        route = loader(path, config.target_length_km())

    if route is None:
        raise RuntimeError("Не удалось подготовить маршрут!")

    print(f"Маршрут подготовлен.")
    print("Старт пробежки...")
    pacer.start_route(route, config.gps_interval_sec(), config.speed_kmh())
    print("Завершение пробежки...")
    print("Готово.")


if __name__ == "__main__":
    main()
