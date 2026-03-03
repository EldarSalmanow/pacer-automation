import json
import random
from collections import defaultdict
from pathlib import Path
from typing import Iterator, List, Tuple

from config import Config
from constants import PATHS_PATH, TEMPLATES_PATH
from utils import calculate_distance

Point = Tuple[float, float]


def _segment_km(p1: Point, p2: Point) -> float:
    """Расстояние между двумя точками в км (через utils)."""
    return calculate_distance(p1[0], p1[1], p2[0], p2[1])


class Route:
    points: List[Point]

    def __init__(self, points: List[Point]):
        self.points = points

    @staticmethod
    def load_from_path(path: str, target_length_km: float = 0.0) -> 'Route':
        """Загрузить маршрут из файла (список точек)."""
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        points = [(float(p[0]), float(p[1])) for p in data]

        if len(points) < 2:
            raise ValueError("Маршрут должен содержать минимум 2 точки")

        return Route(points)

    @staticmethod
    def load_from_template(path: str, target_length_km: float) -> 'Route':
        """Сгенерировать маршрут из графа заданной длины."""
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        nodes = [(float(n[0]), float(n[1])) for n in data["nodes"]]
        edges = [(int(e[0]), int(e[1])) for e in data["edges"]]
        
        # Строим список смежности
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        # Начинаем со случайной вершины и идём по рёбрам
        current = random.randint(0, len(nodes) - 1)
        route = [nodes[current]]
        length = 0.0
        recent = [current]
        
        while length < target_length_km:
            neighbors = adj[current]

            if not neighbors:
                break

            available = [n for n in neighbors if n not in recent[-5:]] or neighbors
            next_node = random.choice(available)
            route.append(nodes[next_node])
            length += _segment_km(nodes[current], nodes[next_node])
            current = next_node
            recent.append(next_node)

            if len(recent) > 5:
                recent.pop(0)
        
        if len(route) < 2:
            raise RuntimeError("Не удалось построить маршрут из графа")

        return Route(route)

    def length(self) -> float:
        """Длина маршрута в км."""
        return sum(_segment_km(self.points[i], self.points[i + 1]) for i in range(len(self.points) - 1))

    def interpolate(self, interval_seconds: float, speed_kmh: float) -> Iterator[Point]:
        """
        Генератор точек вдоль маршрута с заданным интервалом и скоростью.
        Для каждого сегмента интерполирует точки, затем отдаёт конечную точку сегмента.
        """
        for i in range(len(self.points) - 1):
            lat1, lon1 = self.points[i]
            lat2, lon2 = self.points[i + 1]

            dist_km = _segment_km(self.points[i],
                                  self.points[i + 1])
            time_hours = dist_km / speed_kmh if speed_kmh > 0 else 0
            total_steps = max(0, int(time_hours * 3600 / interval_seconds))

            for step in range(total_steps):
                fraction = step / total_steps if total_steps else 1

                yield (lat1 + (lat2 - lat1) * fraction,
                       lon1 + (lon2 - lon1) * fraction)

            yield lat2, lon2


def select_random(path_str: str) -> str:
    path = Path(path_str)

    if not path.exists():
        raise FileNotFoundError(f'Путь {path_str} некорректен!')

    paths = []

    for child in path.iterdir():
        if child.is_file() and child.suffix.lower() == '.json':
            paths.append(str(child))

    if len(paths) == 0:
        return ''

    return random.choice(paths)

def select_template(config: Config) -> str:
    return select_random(TEMPLATES_PATH)

def select_path(config: Config) -> str:
    return select_random(PATHS_PATH)
