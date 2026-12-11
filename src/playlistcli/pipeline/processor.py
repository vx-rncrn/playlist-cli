from typing import Iterator


class MusicPipeline:
    """Конвейер обработки музыкальных треков."""

    def __init__(self, filters: list):
        self.filters = filters

    def process(self, tracks: list[dict]) -> list[dict]:
        for f in self.filters:
            tracks = f(tracks)
            print(f.__name__, tracks)
        return tracks

    def __len__(self) -> int:
        return len(self.filters)

    def __iter__(self) -> Iterator:
        return iter(self.filters)
