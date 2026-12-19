import logging
from typing import Iterator



logger = logging.getLogger("playlistcli")

class MusicPipeline:
    """Конвейер обработки музыкальных треков."""

    def __init__(self, filters: list):
        self.filters = filters

    def process(self, tracks: list[dict]) -> list[dict]:
        for f in self.filters:
            tracks = f(tracks)
            logger.debug("[%s] Remaining tracks: %s", f.__name__, len(tracks))
        return tracks

    def __len__(self) -> int:
        return len(self.filters)

    def __iter__(self) -> Iterator:
        return iter(self.filters)
