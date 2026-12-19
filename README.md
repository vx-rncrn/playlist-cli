# Playlist Manager

![Python](https://img.shields.io/badge/Python-3.14-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Tests](https://img.shields.io/badge/Tests-14_passed-green)

Консольная утилита для фильтрации, анализа и обработки музыкальных плейлистов.

## Вариант

Лабораторная работа №10.
Вариант ЛР №8: Closure_5.
Предметная область: музыкальные плейлисты.

## Формат данных

Используется JSON, поскольку он позволяет удобно хранить список треков с их характеристиками.

## Структура проекта

```
playlist-cli/
├── main.py
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── data/
│   └── input.json
├── src/
│   └── playlistcli/
│       ├── factories/
│       ├── decorators/
│       ├── analyzers/
│       └── pipeline/
└── tests/
```

## Установка

Проект проверен на Python 3.14.

```bash
python -m pip install -r requirements.txt
```

## Примеры запуска

```bash
python main.py --help
python main.py -i data/input.json -o data/output.json -m process
python main.py -i data/input.json -m analyze
python main.py -i data/input.json -m stats
python main.py -i data/input.json -o data/output.json -m process --genre Rock
python main.py -i data/input.json -o data/output.json -m process --max-seconds 200 --bpm 90 130 -v
```

## Входные данные

```json
[
    {
        "title": "Track A",
        "genre": "Rock",
        "duration": 180,
        "bpm": 120
    }
]
```

Продолжительность указывается в секундах.

## Аргументы CLI

| Аргумент | Назначение |
|---|---|
| -h, --help | Справка |
| -i, --input | Входной JSON-файл |
| -o, --output | Выходной JSON-файл |
| -m, --mode | process, analyze, stats |
| -v, --verbose | Подробный вывод |
| --genre | Фильтр по жанру |
| --max-seconds | Максимальная длительность |
| --bpm | Диапазон BPM |

## Тестирование

```bash
python -m pytest -q
```

Результат: 14 успешно пройденных тестов.

## Автор

Д. Ф., группа ИТ-3.
ПГНИУ, 2026.

## Repository
https://github.com/vx-rncrn/playlist-cli

## Логирование

Логи выводятся в консоль и записываются в data/app.log.

- DEBUG — подробная информация
- INFO — информация о работе программы
- WARNING — предупреждения
- ERROR — ошибки

Для включения DEBUG используется флаг -v.

python main.py -i data/input.json --mode process -v

## Отладка

Для отладки использовался pdb.

python -m pdb "баг_для_closure_5(2).py"

- b — точка останова
- c — продолжить
- n — следующий шаг
- p — значение переменной

Найдено и исправлено 7 ошибок.
Подробнее в REPORT_DEBUGGING.md.

## Профилирование

python -m cProfile -s cumulative main.py -i data/input.json --mode process

python -m timeit -n 1000 -s "from main import create_duration_filter; import json; from pathlib import Path; data=json.loads(Path('data/input.json').read_text(encoding='utf-8'))" "create_duration_filter(200)(data)"

Результаты в REPORT_PROFILING.md.
