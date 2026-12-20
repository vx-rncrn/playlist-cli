"""Декораторы логирования, подсчёта и повторных попыток (ЛР №8)."""

import logging
from functools import wraps
from typing import Any, Callable

logger = logging.getLogger("playlistcli")


def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Логирует вызовы функции, сохраняя исходные метаданные."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        result = func(*args, **kwargs)
        logger.debug("%s args=%s kwargs=%s result=%s",
                     func.__name__, args, kwargs, result)
        return result
    return wrapper


def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Подсчитывает вызовы функции в атрибуте call_count."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def retry(
    times: int = 3,
    exceptions: tuple[type[Exception], ...] = (Exception,),
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Повторяет вызов при заданных исключениях."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for i in range(times):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if i == times - 1:
                        raise
        return wrapper
    return decorator
