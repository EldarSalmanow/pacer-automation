from math import radians, sin, cos, sqrt, atan2
from pathlib import Path

import requests

from config import Config
from constants import APK_FILE_PATH


def download_apk_if_needed(config: Config) -> str:
    apk_path = Path(APK_FILE_PATH)
    apk_url = config.apk_url()

    if not apk_path.is_absolute():
        apk_path = Path.cwd() / apk_path

    if apk_path.exists():
        return str(apk_path)

    if not apk_url:
        raise FileNotFoundError(
            f"APK не найден по пути {apk_path}. "
            f"Задайте 'apk_url' в config.yaml или создайте {apk_path} вручную."
        )

    apk_path.parent.mkdir(parents=True, exist_ok=True)

    response = requests.get(apk_url, timeout=120)
    response.raise_for_status()

    apk_path.write_bytes(response.content)

    return str(apk_path)


def calculate_distance(lat1: float, lon1: float,
                       lat2: float, lon2: float) -> float:
    R = 6371

    lat1_rad = radians(lat1)
    lon1_rad = radians(lon1)
    lat2_rad = radians(lat2)
    lon2_rad = radians(lon2)

    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad

    a = sin(dlat / 2) ** 2 + cos(lat1_rad) * cos(lat2_rad) * sin(dlon / 2) ** 2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return R * c
