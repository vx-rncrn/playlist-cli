import logging
from functools import wraps
from typing import Callable



logger = logging.getLogger("playlistcli")

def log_calls(func: Callable) -> Callable:
    """Логирование вызовов."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        logger.debug("%s args=%s kwargs=%s result=%s", func.__name__, args, kwargs, result)
        return result
    return wrapper


def count_calls(func: Callable) -> Callable:
    """Подсчёт вызовов."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable:
    """Повторные попытки при ошибке."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if i == times - 1:
                        raise
        return wrapper
    return decorator
