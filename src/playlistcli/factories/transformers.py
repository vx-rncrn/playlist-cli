"""Фабрики-замыкания для фильтрации музыкальных треков (ЛР №8)."""

from typing import Any, Callable

Track = dict[str, Any]
TrackFilter = Callable[[list[Track]], list[Track]]


def create_genre_filter(genre: str) -> TrackFilter:
    """Возвращает фильтр по жанру."""
    def filter_genre(tracks: list[Track]) -> list[Track]:
        return [t for t in tracks if t["genre"] == genre]
    return filter_genre


def create_duration_filter(max_seconds: int) -> TrackFilter:
    """Возвращает фильтр по максимальной длительности."""
    def filter_duration(tracks: list[Track]) -> list[Track]:
        return [t for t in tracks if t["duration"] <= max_seconds]
    return filter_duration


def create_bpm_filter(min_bpm: int, max_bpm: int) -> TrackFilter:
    """Возвращает фильтр по темпу с включёнными границами."""
    def filter_bpm(tracks: list[Track]) -> list[Track]:
        return [t for t in tracks if min_bpm <= t["bpm"] <= max_bpm]
    return filter_bpm


def create_pipeline(filters: list[TrackFilter]) -> TrackFilter:
    """Возвращает конвейер последовательного применения фильтров."""
    def pipeline(tracks: list[Track]) -> list[Track]:
        for filter_func in filters:
            tracks = filter_func(tracks)
        return tracks
    return pipeline
