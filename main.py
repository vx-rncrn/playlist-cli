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

    with open(args.input, encoding="utf-8") as file:
        data = json.load(file)

    if args.mode == "process":
        result = mode_process(data, args)

        with open(args.output, "w", encoding="utf-8") as file:
            json.dump(result, file, indent=4, ensure_ascii=False)

        print("Saved:", args.output)

    elif args.mode == "analyze":
        mode_analyze(data, args)

    else:
        mode_stats(data)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
