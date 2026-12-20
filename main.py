"""Консольный интерфейс Playlist Manager."""

import argparse
import logging
import sys
from pathlib import Path
from typing import Optional

# Позволяет запускать main.py из свежего клона до установки пакета.
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from playlistcli import (  # noqa: E402
    MusicPipeline,
    Playlist,
    Track,
    TrackFilter,
    __version__,
    create_bpm_filter,
    create_duration_filter,
    create_genre_filter,
)
from playlistcli.analyzers import show_stats  # noqa: E402
from playlistcli.files import load_data, save_data  # noqa: E402
from playlistcli.logger import setup_logging  # noqa: E402

logger = logging.getLogger("playlistcli")


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    """Разбирает параметры командной строки."""
    parser = argparse.ArgumentParser(
        description="Playlist Manager — обработка музыкальных треков",
        epilog="Пример: python main.py -i data/input.json --genre Rock -v",
    )
    parser.add_argument("-i", "--input", type=str, required=True,
                        help="Путь к входному JSON-файлу")
    parser.add_argument("-o", "--output", type=str,
                        default="data/output.json",
                        help="Выходной JSON (по умолчанию data/output.json)")
    parser.add_argument("-m", "--mode", type=str,
                        choices=["process", "analyze", "stats"],
                        default="process", help="Режим работы")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="Подробный вывод шагов обработки")
    parser.add_argument("--genre", type=str, default=None,
                        help="Жанр трека, например Rock")
    parser.add_argument("--max-seconds", type=int, default=None,
                        help="Максимальная длительность в секундах")
    parser.add_argument("--bpm", nargs=2, type=int, default=None,
                        metavar=("MIN", "MAX"),
                        help="Диапазон BPM включительно")
    return parser.parse_args(argv)


def build_filters(args: argparse.Namespace) -> list[TrackFilter]:
    """Создаёт только заданные пользователем фильтры."""
    filters = []
    if args.genre is not None:
        filters.append(create_genre_filter(args.genre))
    if args.max_seconds is not None:
        filters.append(create_duration_filter(args.max_seconds))
    if args.bpm is not None:
        filters.append(create_bpm_filter(*args.bpm))
    return filters


def mode_process(data: list[Track], args: argparse.Namespace) -> list[Track]:
    """Применяет фильтры через класс-конвейер."""
    pipeline = MusicPipeline(build_filters(args))
    if not len(pipeline):
        logger.warning("No filters selected; using original data")
    return pipeline.process(data)


def mode_analyze(data: list[Track], args: argparse.Namespace) -> None:
    """Применяет фильтры через Playlist и показывает историю."""
    playlist = Playlist(data)
    filters = build_filters(args)
    if not filters:
        logger.warning("No filters selected; using original data")
    for filter_func in filters:
        playlist(filter_func)
        logger.debug("[%s] Remaining tracks: %s",
                     filter_func.__name__, len(playlist))
    logger.info("Tracks: %s", len(playlist))
    logger.info("History: %s", playlist.history())


def mode_stats(
    data: list[Track], args: Optional[argparse.Namespace] = None
) -> None:
    """Выводит статистику, при наличии аргументов применяет фильтры."""
    show_stats(mode_process(data, args) if args is not None else data)


def run(args: argparse.Namespace) -> int:
    """Читает данные, вызывает нужный режим и сохраняет результат."""
    input_path = Path(args.input)
    try:
        data = load_data(input_path)
    except (OSError, RuntimeError) as error:
        logger.error("Cannot read %s: %s", input_path, error)
        return 1
    except (ValueError, RecursionError) as error:
        logger.error("Invalid JSON format: %s", error)
        return 3

    logger.info("Mode: %s; filters: %s", args.mode,
                [f.__name__ for f in build_filters(args)])
    if args.mode == "process":
        output_path = Path(args.output)
        try:
            if output_path.resolve() == input_path.resolve():
                logger.error("Input and output must be different files")
                return 2
            if output_path.resolve() == (Path(__file__).resolve().parent /
                                         "data" / "app.log").resolve():
                logger.error("Output cannot overwrite the log")
                return 2
            if output_path.exists() and output_path.samefile(input_path):
                logger.error("Input and output must be different files")
                return 2
            save_data(output_path, mode_process(data, args))
        except (OSError, RuntimeError, ValueError) as error:
            logger.error("Cannot write %s: %s", output_path, error)
            return 2
    elif args.mode == "analyze":
        mode_analyze(data, args)
    else:
        mode_stats(data, args)
    return 0


def main(argv: Optional[list[str]] = None) -> int:
    """Настраивает журнал и возвращает код завершения программы."""
    args = parse_args(argv)
    log_path = Path(__file__).resolve().parent / "data" / "app.log"
    try:
        setup_logging(log_path, args.verbose)
    except OSError as error:
        logging.error("Cannot create log: %s", error)
        return 2
    logger.info("Application started, version %s", __version__)
    logger.debug("Arguments: %s", args)
    code = run(args)
    logger.info("Application finished, exit code: %s", code)
    return code


if __name__ == "__main__":
    sys.exit(main())
