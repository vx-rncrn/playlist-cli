import logging
from typing import Callable



logger = logging.getLogger("playlistcli")

class Playlist:
    """Класс музыкального плейлиста."""

    def __init__(self, tracks: list[dict]):
        self._tracks = tracks.copy()
        self._history = []

    def __call__(self, filter_func: Callable) -> "Playlist":
        self._tracks = filter_func(self._tracks)
        self._history.append(filter_func.__name__)
        return self

    def __len__(self) -> int:
        return len(self._tracks)

    def __str__(self) -> str:
        return str(self._tracks[:3])

    def history(self) -> list[str]:
        return self._history.copy()
    
    
def show_stats(data: list[dict]) -> None:
    """Вывод статистики плейлиста."""
    logger.info("Tracks: %s", len(Playlist(data)))
    logger.info("Genres: %s", sorted({t["genre"] for t in data}))
    logger.info("Total duration: %s", sum(t["duration"] for t in data))

    if data:
        logger.info("Average BPM: %s", sum(t["bpm"] for t in data) / len(data))
    
