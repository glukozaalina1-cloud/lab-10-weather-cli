"""Класс отчёта, поддерживающий последовательное применение преобразователей."""
from collections.abc import Callable, Iterable

class WeatherReport:
    """Хранит показания метеостанции и историю преобразований."""
    def __init__(self, data: Iterable[float]) -> None:
        self._data = list(data)
        self._history: list[str] = []

    def __call__(self, transformer: Callable[[list[float]], list[float]]) -> "WeatherReport":
        """Применяет преобразователь и записывает его имя в историю."""
        self._data = transformer(self._data)
        self._history.append(transformer.__name__)
        return self

    def __len__(self) -> int:
        return len(self._data)

    def __str__(self) -> str:
        return f"WeatherReport: {self._data[:5]}"

    def history(self) -> list[str]:
        return self._history.copy()

    @property
    def data(self) -> list[float]:
        return self._data.copy()
