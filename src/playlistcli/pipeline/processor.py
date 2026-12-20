"""Класс последовательной обработки треков (ЛР №8)."""

import logging
from typing import Iterator

from ..factories import Track, TrackFilter

logger = logging.getLogger("playlistcli")


class MusicPipeline:
    """Конвейер обработки музыкальных треков."""

    def __init__(self, filters: list[TrackFilter]) -> None:
        """Сохраняет последовательность фильтров."""
        self.filters = filters

    def process(self, tracks: list[Track]) -> list[Track]:
        """Выполняет фильтры по порядку и журналирует число треков."""
        for filter_func in self.filters:
            tracks = filter_func(tracks)
            logger.debug("[%s] Remaining tracks: %s",
                         filter_func.__name__, len(tracks))
        return tracks

    def __len__(self) -> int:
        """Возвращает количество фильтров."""
        return len(self.filters)

    def __iter__(self) -> Iterator[TrackFilter]:
        """Позволяет перебирать фильтры конвейера."""
        return iter(self.filters)
