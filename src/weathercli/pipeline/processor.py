"""Класс последовательного применения преобразователей."""
from collections.abc import Callable, Iterable

class WeatherPipeline:
    """Хранит преобразователи и применяет их к входным данным."""
    def __init__(self, transformers: Iterable[Callable[[list[float]], list[float]]]) -> None:
        self._transformers = list(transformers)

    def process(self, data: list[float], verbose: bool = True) -> list[float]:
        """Последовательно обрабатывает данные; verbose включает вывод шагов."""
        result = data
        for transformer in self._transformers:
            result = transformer(result)
            if verbose:
                print(f"[PIPELINE] Преобразователь: {transformer.__name__}")
                print(f"[PIPELINE] Промежуточный результат: {result}")
        return result

    def __len__(self) -> int:
        return len(self._transformers)

    def __iter__(self):
        return iter(self._transformers)
