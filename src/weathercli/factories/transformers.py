"""Фабрики функций-преобразователей погодных показаний."""
from collections.abc import Callable, Iterable

NumberList = list[float]
Transformer = Callable[[NumberList], NumberList]

def create_celsius_to_fahrenheit() -> Transformer:
    """Возвращает преобразователь градусов Цельсия в Фаренгейты."""
    def transformer(data: NumberList) -> NumberList:
        return [value * 9 / 5 + 32 for value in data]
    transformer.__name__ = "celsius_to_fahrenheit"
    return transformer

def create_rainfall_filter(min_mm: float) -> Transformer:
    """Возвращает фильтр, оставляющий значения не ниже min_mm."""
    def transformer(data: NumberList) -> NumberList:
        return [value for value in data if value >= min_mm]
    transformer.__name__ = "rainfall_filter"
    return transformer

def create_pressure_normalizer(reference: float) -> Transformer:
    """Возвращает преобразователь, вычитающий опорное значение."""
    def transformer(data: NumberList) -> NumberList:
        return [value - reference for value in data]
    transformer.__name__ = "pressure_normalizer"
    return transformer

def create_pipeline(transformers: Iterable[Transformer]) -> Transformer:
    """Создаёт функцию-конвейер из последовательности преобразователей."""
    steps = list(transformers)
    def pipeline(data: NumberList) -> NumberList:
        result = data
        for transformer in steps:
            result = transformer(result)
        return result
    return pipeline
