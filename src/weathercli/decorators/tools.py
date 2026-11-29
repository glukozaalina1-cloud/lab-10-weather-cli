"""Декораторы логирования, подсчёта вызовов и повторного запуска."""
from functools import wraps
from typing import Any, Callable, TypeVar, cast

F = TypeVar("F", bound=Callable[..., Any])

def log_calls(func: F) -> F:
    """Печатает имя функции, аргументы и результат её вызова."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"[LOG] Вызов функции: {func.__name__}")
        print(f"[LOG] Аргументы: {args}")
        if kwargs:
            print(f"[LOG] Именованные аргументы: {kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOG] Результат: {result}")
        return result
    return cast(F, wrapper)

def count_calls(func: F) -> F:
    """Считает количество вызовов декорированной функции."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0  # type: ignore[attr-defined]
    return cast(F, wrapper)

def retry(times: int = 3) -> Callable[[F], F]:
    """Повторяет вызов функции до times раз при возникновении исключения."""
    if times < 1:
        raise ValueError("times должно быть не меньше 1")
    def decorator(func: F) -> F:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise
            raise RuntimeError("Недостижимая ветвь retry")
        return cast(F, wrapper)
    return decorator
