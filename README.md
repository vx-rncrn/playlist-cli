# Playlist Manager CLI

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Tests](https://img.shields.io/badge/unittest-21_passed-green)

Консольная утилита для фильтрации, анализа и обработки музыкальных плейлистов. Поддерживает фильтры по жанру, длительности и BPM.

## Вариант

Лабораторная работа №10. Вариант ЛР №8: **Closure_5**. Предметная область — музыкальные треки и плейлисты; тип данных — `list[dict]`.

## Формат данных

Используется JSON, поскольку каждый трек содержит несколько именованных полей разных типов.

## Структура проекта

```
playlist-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── pyproject.toml
├── main.py
├── data/
│   ├── input.json
│   ├── output.json               # создаётся при запуске
│   └── app.log                   # создаётся при запуске
├── src/
│   └── playlistcli/
│       ├── __init__.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       ├── pipeline/
│       │   ├── __init__.py
│       │   └── processor.py
│       ├── files.py
│       └── logger.py
├── tests/
│   ├── __init__.py
│   ├── test_factories.py
│   ├── test_decorators.py
│   ├── test_analyzers.py
│   ├── test_pipeline.py
│   └── test_fixed_playlist.py
├── examples/
│   └── demo_usage.sh
├── screenshots/
├── fixed_playlist.py
├── REPORT_DEBUGGING.md
└── REPORT_PROFILING.md
```

Папки `factories`, `decorators`, `analyzers` и `pipeline` содержат четыре части ЛР №8. `files.py` отвечает за чтение и запись, `logger.py` — за журнал, `main.py` — за CLI. `fixed_playlist.py`, `test_fixed_playlist.py` и два дополнительных отчёта относятся к ЛР №11. `output.json` и `app.log` не коммитятся.

## Установка

Python 3.10 или новее. Контрольная проверка проведена на Python 3.12.16 (Linux). Выполняйте команды из корня проекта.

```bash
git clone https://github.com/vx-rncrn/playlist-cli.git
cd playlist-cli
python -m pip install -e .
```

Основной программе и тестам `unittest` не нужны внешние библиотеки. Для работы с `pytest` можно дополнительно установить зависимости:

```bash
python -m pip install -r requirements.txt
```

После установки пакет импортируется обычным способом:

```bash
python -c "from playlistcli.factories import create_genre_filter"
```

При отсутствии интернета `python main.py` работает без установки. Для запуска тестов и импортов без установки укажите путь к исходному пакету:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover tests -v
```

В Linux: `PYTHONPATH=src python -m unittest discover tests -v`.

## Примеры запуска

```bash
python main.py --help
python main.py -i data/input.json -o data/output.json -m process
python main.py -i data/input.json -m analyze --genre Rock
python main.py -i data/input.json -m stats
python main.py -i data/input.json -o data/output.json -m process --genre Rock
python main.py -i data/input.json -o data/output.json -m process --max-seconds 200 --bpm 90 130 -v
```

- `process` — сохраняет отфильтрованные треки в JSON.
- `analyze` — показывает количество треков и историю применённых фильтров.
- `stats` — выводит количество треков, уникальные жанры, суммарную длительность в секундах и средний BPM. Для пустого набора средний BPM не определён (`N/A`).

Фильтры необязательны. Если ни один фильтр не задан, исходные данные обрабатываются без изменений с предупреждением. Если заданы несколько фильтров, они применяются по порядку: жанр, длительность, BPM.

Команды демонстрации также собраны в `examples/demo_usage.sh` (Linux):

```bash
bash examples/demo_usage.sh
```

## Входные данные

```json
[
    {"title": "Track A", "genre": "Rock", "duration": 180, "bpm": 120}
]
```

Продолжительность указывается в секундах, BPM — целым числом. Входной и выходной файлы используют UTF-8.

## Аргументы CLI

| Аргумент | Короткий | Тип | По умолчанию | Назначение |
|---|:---:|---|---|---|
| `--input` | `-i` | `str` | обязательный | Путь к JSON-файлу |
| `--output` | `-o` | `str` | `data/output.json` | Выходной файл режима `process` |
| `--mode` | `-m` | `str` | `process` | `process`, `analyze`, `stats` |
| `--verbose` | `-v` | флаг | `False` | Подробный вывод |
| `--help` | `-h` | флаг | — | Справка |
| `--genre` | — | `str` | `None` | Фильтр по жанру |
| `--max-seconds` | — | `int` | `None` | Максимальная длительность |
| `--bpm` | — | два `int` | `None` | Нижняя и верхняя границы BPM включительно |

Коды завершения: `0` — успех; `1` — ошибка чтения; `2` — ошибка записи или аргументов; `3` — неверный формат данных. Все ошибки ввода-вывода проверены отдельно: см. `REPORT.md`.

## Тестирование

```bash
python -m unittest discover tests -v
```

Результат контрольного запуска: **21 тест, все прошли** (14 тестов ЛР №10 и 7 тестов ЛР №11). Для запуска через pytest после установки зависимостей: `python -m pytest -q`.

## Автор

Данил Фролов, группа ИТ-3, ПГНИУ, 2026.

Репозиторий: https://github.com/vx-rncrn/playlist-cli

## Логирование (ЛР №10–11)

Логи записываются в `data/app.log` в режиме дозаписи с временем и уровнем (`DEBUG`, `INFO`, `WARNING`, `ERROR`), а также выводятся в консоль. Флаг `-v` включает подробный консольный вывод с количеством треков после каждого фильтра.

## Отладка (ЛР №11)

Для демонстрации исправленной программы после отладки:

```bash
python fixed_playlist.py
python -m unittest discover -s tests -p test_fixed_playlist.py -v
```

Первоначальный файл с ошибками был предоставлен отдельно. Для повторения отладки из папки с исходным файлом:

```bash
python -m pdb "баг_для_closure_5(2).py"
```

В отладчике ввести `b 225` (точка останова), `c` (продолжить),
`p playlist1._history is playlist2._history` (просмотр значения),
`n` (шаг), `p playlist2.history()` (проверка истории), `q` (выход).
Результаты поиска и исправления семи ошибок приведены в `REPORT_DEBUGGING.md`.

## Профилирование (ЛР №11)

Команды для cProfile и timeit:

```bash
python -m cProfile -s cumulative main.py -i data/input.json --mode process
python -m timeit -n 1000 -s "from main import create_duration_filter; import json; from pathlib import Path; data=json.loads(Path('data/input.json').read_text(encoding='utf-8'))" "create_duration_filter(200)(data)"
```

Топ-5 функций, сравнение режимов и рекомендация по оптимизации — в `REPORT_PROFILING.md`.
