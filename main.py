from pathlib import Path
import logging
import sys
import argparse
import json
from contextlib import redirect_stdout
from io import StringIO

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
        print("Warning: no filters selected")

    if args.verbose:
        return pipeline.process(data)

    with redirect_stdout(StringIO()):
        return pipeline.process(data)


def mode_analyze(data, args):
    playlist = Playlist(data)

    for f in build_filters(args):
        playlist(f)

    print("Tracks:", len(playlist))
    print("History:", playlist.history())


def mode_stats(data):
    print("Tracks:", len(Playlist(data)))
    print("Genres:", sorted({t["genre"] for t in data}))
    print("Total duration:", sum(t["duration"] for t in data))

    if data:
        print("Average BPM:", sum(t["bpm"] for t in data) / len(data))


def main() -> int:
    args = parse_args()

    log_path = Path(__file__).parent / "data" / "app.log"

    try:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        logging.basicConfig(
            filename=log_path,
            filemode="a",
            encoding="utf-8",
            level=logging.INFO,
            format="[%(asctime)s] [%(levelname)s] %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
    except OSError:
        print("Error: cannot create log")
        return 2

    logging.info("Application started")
    logging.info("Arguments: %s", args)

    input_path = Path(args.input)

    try:
        text = input_path.read_text(encoding="utf-8")
    except OSError:
        print("Error: cannot read", input_path)
        logging.error("Input file error")
        return 1
    except UnicodeError:
        print("Error: invalid encoding")
        logging.error("Invalid encoding")
        return 3

    try:
        if not text.strip():
            print("Warning: empty file")
            logging.warning("Empty input file")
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
        print("Error: invalid JSON format")
        logging.error("Invalid JSON format")
        return 3

    logging.info("Loaded %s tracks", len(data))
    logging.info("Filters: %s", [
        f.__name__ for f in build_filters(args)
    ])
    logging.info("Mode: %s", args.mode)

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
            print("Error: cannot write", output_path)
            logging.error("Output file error")
            return 2

        print("Saved:", output_path)
        logging.info("Saved result: %s", output_path)

    elif args.mode == "analyze":
        mode_analyze(data, args)

    else:
        mode_stats(data)

    logging.info("Processing completed")
    logging.info("Application finished")
    return 0

if __name__ == "__main__":
    sys.exit(main())
