from typing import Callable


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
    print("Tracks:", len(Playlist(data)))
    print("Genres:", sorted({t["genre"] for t in data}))
    print("Total duration:", sum(t["duration"] for t in data))

    if data:
        print("Average BPM:", sum(t["bpm"] for t in data) / len(data))
    
