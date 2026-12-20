#!/usr/bin/env bash
# Запуск из любой папки; Python 3.10 или новее.
set -e
cd "$(dirname "$0")/.."
python main.py --help
python main.py -i data/input.json -o data/output.json --mode process
python main.py -i data/input.json --mode analyze --genre Rock
python main.py -i data/input.json --mode stats
python main.py -i data/input.json --mode process --genre Rock
python main.py -i data/input.json --mode process --max-seconds 200 --bpm 90 130 -v
