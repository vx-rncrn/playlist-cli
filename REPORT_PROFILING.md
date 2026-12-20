# ЛР №11. Профилирование Playlist Manager

Вариант: Closure_5. Проверка исправленного проекта: 20.12.2026, Linux, Python 3.12.16.
Вход: пять треков из `data/input.json`. Фильтры: Rock, до 200 секунд, BPM 90–130.

## 1. Профилирование через cProfile

Измерен вызов конвейера `MusicPipeline.process()` при 1000 последовательных запусках.
Импорт модулей, чтение файлов и вывод лога исключены из замера.

Всего вызовов: 13006 (13006 примитивных).
Время выполнения: 0.002910 с.

| Функция | Вызовов | Общее время, с (cumulative) |
|---|---:|---:|
| `processor.py:18(process)` | 1000 | 0.002900 |
| `logging/__init__.py:1517(debug)` | 3000 | 0.000714 |
| `transformers.py:11(filter_genre)` | 1000 | 0.000238 |
| `logging/__init__.py:1790(isEnabledFor)` | 3000 | 0.000207 |
| `transformers.py:18(filter_duration)` | 1000 | 0.000191 |

## 2. Профилирование через timeit

Время 1000 вызовов каждого режима на одних данных и с одинаковыми фильтрами.
Ввод-вывод и логирование не измеряются; сравниваются обработчики режимов.

| Режим | Время, с |
|---|---:|
| process | 0.002023 |
| analyze | 0.002960 |
| stats | 0.003900 |
| duration_filter | 0.000492 |

В этом замере быстрее всего `process`, медленнее всего `stats`. Время зависит от компьютера и объёма данных.

## 3. Рекомендация по оптимизации

В режиме stats можно вычислять суммарную длительность, BPM и множество жанров за один проход по трекам. Это уменьшит число проходов по данным.

## 4. Воспроизведение измерений

Запустить Python из корня проекта и выполнить:

```python
import cProfile
import logging
import pstats
import timeit
from pathlib import Path
from main import (parse_args, mode_process, mode_analyze, mode_stats,
                  create_duration_filter, build_filters, MusicPipeline)
from playlistcli.files import load_data

logging.disable(logging.CRITICAL)
args = parse_args(["-i", "data/input.json", "--genre", "Rock",
                   "--max-seconds", "200", "--bpm", "90", "130"])
data = load_data(Path(args.input))
pipeline = MusicPipeline(build_filters(args))

profiler = cProfile.Profile()
profiler.enable()
for _ in range(1000):
    pipeline.process(data)
profiler.disable()
pstats.Stats(profiler).sort_stats("cumulative").print_stats(5)

for name, fn in [
    ("process", lambda: mode_process(data, args)),
    ("analyze", lambda: mode_analyze(data, args)),
    ("stats", lambda: mode_stats(data, args)),
    ("duration_filter", lambda: create_duration_filter(200)(data)),
]:
    print(name, timeit.timeit(fn, number=1000))
```

Команда профилирования полного запуска CLI:

```bash
python -m cProfile -s cumulative main.py -i data/input.json --mode process
```
