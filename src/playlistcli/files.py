"""Загрузка, проверка и сохранение JSON-файлов."""

import json
import logging
from pathlib import Path

from .factories import Track

logger = logging.getLogger("playlistcli")


def _reject_constant(value: str) -> None:
    """Отклоняет NaN и Infinity, которые не входят в стандарт JSON."""
    raise ValueError(f"non-standard JSON constant: {value}")


def load_data(path: Path) -> list[Track]:
    """Читает UTF-8 JSON и проверяет структуру музыкальных треков."""
    text = path.read_text(encoding="utf-8").removeprefix("\ufeff")
    if not text.strip():
        logger.warning("Empty input file")
        data = []
    else:
        data = json.loads(text, parse_constant=_reject_constant)
    if not isinstance(data, list):
        raise ValueError("expected a list of tracks")
    for track in data:
        if not isinstance(track, dict):
            raise ValueError("expected track objects")
        if not isinstance(track.get("title"), str):
            raise ValueError("title must be a string")
        if not isinstance(track.get("genre"), str):
            raise ValueError("genre must be a string")
        if type(track.get("duration")) is not int:
            raise ValueError("duration must be an integer")
        if type(track.get("bpm")) is not int:
            raise ValueError("bpm must be an integer")
    logger.info("Loaded %s tracks from %s (%s characters)",
                len(data), path, len(text))
    return data


def save_data(path: Path, tracks: list[Track]) -> None:
    """Создаёт выходную папку и записывает результат в UTF-8 JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(tracks, indent=4, ensure_ascii=False, allow_nan=False)
    path.write_text(text + "\n", encoding="utf-8")
    logger.info("Saved result: %s", path)
