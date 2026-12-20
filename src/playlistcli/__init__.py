"""Playlist Manager — пакет обработки музыкальных плейлистов."""

from .analyzers import Playlist, show_stats
from .decorators import count_calls, log_calls, retry
from .factories import (
    Track,
    TrackFilter,
    create_bpm_filter,
    create_duration_filter,
    create_genre_filter,
    create_pipeline,
)
from .pipeline import MusicPipeline

__version__ = "1.0.0"

__all__ = ["create_genre_filter", "create_duration_filter",
           "create_bpm_filter", "create_pipeline", "log_calls",
           "count_calls", "retry", "Playlist", "MusicPipeline",
           "show_stats", "Track", "TrackFilter", "__version__"]
