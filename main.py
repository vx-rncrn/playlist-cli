from pathlib import Path
import logging
import sys
import argparse
import json
from src.playlistcli.logger import setup_logging
logger = logging.getLogger("playlistcli")
from src.playlistcli.analyzers.analyzer import show_stats

from src.playlistcli import (
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter,
    Playlist,
    MusicPipeline
)


def parse_args():
    parser = argparse.ArgumentParser(description="Playlist Manager")

    parser.add_argument("-i", "--input", required=True,
                        help="Input JSON file")
    parser.add_argument("-o", "--output", default="data/output.json",
                        help="Output JSON file")
    parser.add_argument("-m", "--mode",
                        choices=["process", "analyze", "stats"],
                        default="process", help="Operation mode")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="Detailed output")

    parser.add_argument("--genre", type=str, help="Track genre")
    parser.add_argument("--max-seconds", type=int, help="Maximum duration")
    parser.add_argument("--bpm", nargs=2, type=int, help="BPM range")

    return parser.parse_args()


def build_filters(args):
    filters = []

    if args.genre is not None:
        filters.append(create_genre_filter(args.genre))

    if args.max_seconds is not None:
        filters.append(create_duration_filter(args.max_seconds))

    if args.bpm is not None:
        filters.append(create_bpm_filter(*args.bpm))

    return filters


def mode_process(data, args):
    pipeline = MusicPipeline(build_filters(args))

    if not len(pipeline):
        logger.warning("No filters selected")

    return pipeline.process(data)


def mode_analyze(data, args):
    playlist = Playlist(data)

    for f in build_filters(args):
        playlist(f)

    logger.info("Tracks: %s", len(playlist))
    logger.info("History: %s", playlist.history())


def mode_stats(data):
    show_stats(data)


def main() -> int:
    args = parse_args()

    log_path = Path(__file__).parent / "data" / "app.log"

    try:
        setup_logging(log_path, args.verbose)
    except OSError:
        logging.error("Cannot create log")
        return 2

    logger.info("Application started")
    logger.debug("Arguments: %s", args)

    input_path = Path(args.input)

    try:
        text = input_path.read_text(encoding="utf-8")
    except OSError:
        logger.error("Cannot read %s", input_path)
        return 1
    except UnicodeError:
        logger.error("Invalid encoding")
        return 3

    try:
        if not text.strip():
            logger.warning("Empty input file")
            data = []
        else:
            data = json.loads(text)

        if not isinstance(data, list):
            raise ValueError()

        for track in data:
            if not isinstance(track, dict):
                raise ValueError()
            if not isinstance(track.get("title"), str):
                raise ValueError()
            if not isinstance(track.get("genre"), str):
                raise ValueError()
            if type(track.get("duration")) is not int:
                raise ValueError()
            if type(track.get("bpm")) is not int:
                raise ValueError()

    except ValueError:
        logger.error("Invalid JSON format")
        return 3

    logger.info("Loaded %s tracks", len(data))
    logger.info("Filters: %s", [
        f.__name__ for f in build_filters(args)
    ])
    logger.info("Mode: %s", args.mode)

    if args.mode == "process":
        result = mode_process(data, args)
        output_path = Path(args.output)

        try:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(
                json.dumps(result, indent=4, ensure_ascii=False),
                encoding="utf-8"
            )
        except OSError:
            logger.error("Cannot write %s", output_path)
            return 2

        logger.info("Saved result: %s", output_path)

    elif args.mode == "analyze":
        mode_analyze(data, args)

    else:
        mode_stats(data)

    logger.info("Processing completed")
    logger.info("Application finished")
    return 0

if __name__ == "__main__":
    sys.exit(main())
