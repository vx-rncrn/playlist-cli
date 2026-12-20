"""Класс плейлиста и статистические показатели."""

import logging

from ..factories import Track, TrackFilter

logger = logging.getLogger("playlistcli")


class Playlist:
    """Класс музыкального плейлиста с историей операций."""

    def __init__(self, tracks: list[Track]) -> None:
        """Сохраняет копию списка и создаёт пустую историю."""
        self._tracks = tracks.copy()
        self._history: list[str] = []

    def __call__(self, filter_func: TrackFilter) -> "Playlist":
        """Применяет фильтр, запоминает его имя и возвращает объект."""
        self._tracks = filter_func(self._tracks)
        self._history.append(filter_func.__name__)
        return self

    def __len__(self) -> int:
        """Возвращает количество треков."""
        return len(self._tracks)

    def __str__(self) -> str:
        """Возвращает строку с первыми тремя треками."""
        return str(self._tracks[:3])

    def history(self) -> list[str]:
        """Возвращает копию истории операций."""
        return self._history.copy()


def show_stats(data: list[Track]) -> None:
    """Выводит количество треков, жанры, длительность и средний BPM."""
    logger.info("Tracks: %s", len(Playlist(data)))
    logger.info("Genres: %s", sorted({track["genre"] for track in data}))
    logger.info("Total duration: %s", sum(track["duration"] for track in data))
    if data:
        logger.info("Average BPM: %s",
                    sum(track["bpm"] for track in data) / len(data))
    else:
        logger.info("Average BPM: N/A")
