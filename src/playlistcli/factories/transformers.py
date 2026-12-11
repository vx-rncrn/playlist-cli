from typing import Callable

def create_genre_filter(genre: str) -> Callable:
    """Фильтр по жанру."""
    def filter_genre(tracks):
        return [t for t in tracks if t["genre"] == genre]
    return filter_genre


def create_duration_filter(max_seconds: int) -> Callable:
    """Фильтр по длительности."""
    def filter_duration(tracks):
        return [t for t in tracks if t["duration"] <= max_seconds]
    return filter_duration


def create_bpm_filter(min_bpm: int, max_bpm: int) -> Callable:
    """Фильтр по темпу."""
    def filter_bpm(tracks):
        return [t for t in tracks if min_bpm <= t["bpm"] <= max_bpm]
    return filter_bpm


def create_pipeline(filters: list) -> Callable:
    """Создание конвейера фильтров."""
    def pipeline(tracks):
        for f in filters:
            tracks = f(tracks)
        return tracks
    return pipeline
