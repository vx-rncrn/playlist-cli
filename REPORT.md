# Отчёт по лабораторной работе № 10

Проект: Playlist Manager CLI

Вариант ЛР №8: Closure_5

Автор: Фролов Данил, группа ИТ-3

Дата контрольной проверки: 20.12.2026

Репозиторий: https://github.com/vx-rncrn/playlist-cli

## 1. Предметная область и формат данных

Консольная утилита обрабатывает музыкальный плейлист: фильтрует треки по жанру, длительности и BPM, выполняет анализ и выводит статистику. Тип данных - `list[dict]`. Используется JSON, так как он позволяет хранить записи с несколькими полями разных типов.

Пример входных данных (`data/input.json`):

```json
[
    {"title": "Track A", "genre": "Rock", "duration": 180, "bpm": 120}
]
```

Все четыре части ЛР №8 перенесены в отдельные подпакеты `factories`, `decorators`, `analyzers`, `pipeline`. CLI использует их готовые функции и классы. Чтение и запись выделены в `files.py`, журнал - в `logger.py`. В `examples/demo_usage.sh` приведены команды демонстрации. Пакет устанавливается через `python -m pip install -e .` и импортируется как `playlistcli`.

## 2. Аргументы CLI

| Аргумент | Короткий | Тип | По умолчанию | Назначение |
|---|:---:|---|---|---|
| `--input` | `-i` | `str` | обязательный | Входной JSON-файл |
| `--output` | `-o` | `str` | `data/output.json` | Выходной JSON режима `process` |
| `--mode` | `-m` | `str` | `process` | `process`, `analyze`, `stats` |
| `--verbose` | `-v` | флаг | `False` | Подробный вывод |
| `--help` | `-h` | флаг | — | Справка |
| `--genre` | — | `str` | `None` | Фильтр по жанру |
| `--max-seconds` | — | `int` | `None` | Максимальная длительность |
| `--bpm` | — | два `int` | `None` | Диапазон BPM включительно |

## 3. Проверка запуска

```bash
python main.py --help
python main.py -i data/input.json -o data/output.json -m process
python main.py -i data/input.json -m analyze --genre Rock
python main.py -i data/input.json -m stats
python main.py -i data/input.json -o data/output.json -m process --genre Rock
python main.py -i data/input.json -o data/output.json -m process --max-seconds 200 --bpm 90 130 -v
```

Все команды завершились с кодом 0. В режиме `process` создаётся файл результата. Без фильтров все пять исходных треков сохранены без изменений. При фильтрации по жанру Rock или по длительности до 200 секунд и BPM 90–130 остаются Track A и Track C.

Результаты `analyze --genre Rock`:

```text
Tracks: 2
History: ['filter_genre']
```

Результаты `stats` без фильтров:

```text
Tracks: 5
Genres: ['Pop', 'Rap', 'Rock']
Total duration: 980
Average BPM: 112.0
```

При запуске `stats --genre Rock` выводятся 2 трека, суммарная длительность 330 секунд и средний BPM 115.0. Отдельные фильтры также проверены: `--max-seconds 200` оставляет A, C, D; `--bpm 90 110` оставляет B, C, E.

## 4. Модульные тесты

Команда `python -m unittest discover tests -v`.

```text
test_filter (test_analyzers.TestPlaylist.test_filter) ... ok
test_history (test_analyzers.TestPlaylist.test_history) ... ok
test_len (test_analyzers.TestPlaylist.test_len) ... ok
test_str (test_analyzers.TestPlaylist.test_str) ... ok
test_count (test_decorators.TestDecorators.test_count) ... ok
test_log (test_decorators.TestDecorators.test_log) ... ok
test_retry (test_decorators.TestDecorators.test_retry) ... ok
test_bpm (test_factories.TestFactories.test_bpm) ... ok
test_duration (test_factories.TestFactories.test_duration) ... ok
test_genre (test_factories.TestFactories.test_genre) ... ok
test_pipeline (test_factories.TestFactories.test_pipeline) ... ok
test_bpm (test_fixed_playlist.TestPlaylistFixes.test_bpm) ... ok
test_duration (test_fixed_playlist.TestPlaylistFixes.test_duration) ... ok
test_genre (test_fixed_playlist.TestPlaylistFixes.test_genre) ... ok
test_history (test_fixed_playlist.TestPlaylistFixes.test_history) ... ok
test_length (test_fixed_playlist.TestPlaylistFixes.test_length) ... ok
test_pipeline (test_fixed_playlist.TestPlaylistFixes.test_pipeline) ... ok
test_process (test_fixed_playlist.TestPlaylistFixes.test_process) ... ok
test_iter (test_pipeline.TestPipeline.test_iter) ... ok
test_len (test_pipeline.TestPipeline.test_len) ... ok
test_process (test_pipeline.TestPipeline.test_process) ... ok

----------------------------------------------------------------------
Ran 21 tests in 0.001s

OK
```

14 тестов ЛР №10 и 7 тестов ЛР №11 - всего 21. Все тесты прошли. Требуемый минимум по методичке ЛР №10 - 8 тестов. Обработка ошибок проверена ручными запусками в разделе 5.

## 5. Проверка обработки ошибок

Контрольные проверки выполнены на Linux, Python 3.12.16. Коды завершения получены непосредственно от запущенной программы. Временные файлы созданы в `data/checks/` и удалены после проверки.

| Сценарий | Команда | Сообщение (основная часть) | Ожидаемый код | Фактический код |
|---|---|---|:---:|:---:|
| Несуществующий файл | `python main.py -i data/checks/missing.json` | `Cannot read data/checks/missing.json: [Errno 2] No such file or directory: 'data/checks/missing.json'` | 1 | 1 |
| Каталог вместо файла | `python main.py -i data/checks` | `Cannot read data/checks: [Errno 21] Is a directory: 'data/checks'` | 1 | 1 |
| Пустой файл | `python main.py -i data/checks/empty.json -o data/checks/empty-out.json` | `Empty input file` | 0 | 0 |
| Некорректный JSON | `python main.py -i data/checks/broken.json` | `Invalid JSON format: Expecting property name enclosed in double quotes: line 1 column 3 (char 2)` | 3 | 3 |
| Неверная структура JSON | `python main.py -i data/checks/invalid.json` | `Invalid JSON format: title must be a string` | 3 | 3 |
| Нет прав на чтение | `python main.py -i data/checks/read-denied.json` | `Cannot read data/checks/read-denied.json: [Errno 13] Permission denied: 'data/checks/read-denied.json'` | 1 | 1 |
| Нет прав на запись | `python main.py -i data/input.json -o data/checks/write-denied/out.json` | `Cannot write data/checks/write-denied/out.json: [Errno 13] Permission denied: 'data/checks/write-denied/out.json'` | 2 | 2 |
| Каталог вместо результата | `python main.py -i data/input.json -o data/checks` | `Cannot write data/checks: [Errno 21] Is a directory: 'data/checks'` | 2 | 2 |

Проверка прав была реальной: для входного файла временно использованы права `000`, для выходной директории - `555`, запуск выполнялся от обычного пользователя Linux. Пустой файл обработан как пустой список, каталог результата создаётся автоматически. Трейсбеков в штатных сценариях не возникло.

Для воспроизведения теста прав на Linux (сначала создать отдельные тестовые файлы):

```bash
mkdir -p data/checks/write-denied
printf '[]' > data/checks/read-denied.json
chmod 000 data/checks/read-denied.json
python main.py -i data/checks/read-denied.json
echo $?
chmod 600 data/checks/read-denied.json
chmod 555 data/checks/write-denied
python main.py -i data/input.json -o data/checks/write-denied/out.json
echo $?
chmod 755 data/checks/write-denied
```

В PowerShell код предыдущей команды можно проверить через `$LASTEXITCODE`.

## 6. Журнал работы

8 строк реального `data/app.log` после запуска с фильтрами и `-v`:

```text
[2026-12-20 17:29:34] [INFO] Application started, version 1.0.0
[2026-12-20 17:29:34] [DEBUG] Arguments: Namespace(input='data/input.json', output='data/output.json', mode='process', verbose=True, genre=None, max_seconds=200, bpm=[90, 130])
[2026-12-20 17:29:34] [INFO] Loaded 5 tracks from data/input.json (359 characters)
[2026-12-20 17:29:34] [INFO] Mode: process; filters: ['filter_duration', 'filter_bpm']
[2026-12-20 17:29:34] [DEBUG] [filter_duration] Remaining tracks: 3
[2026-12-20 17:29:34] [DEBUG] [filter_bpm] Remaining tracks: 2
[2026-12-20 17:29:34] [INFO] Saved result: data/output.json
[2026-12-20 17:29:34] [INFO] Application finished, exit code: 0
```

Журнал записывается в режиме `a`, содержит отметку времени, уровень, версию программы, аргументы, загрузку, фильтры, результат и завершение. При повторном запуске старые записи сохраняются.

## 7. Проверка запуска из отдельной копии

Проверка проведена на скачанной из публичного репозитория копии актуального кода (базовый коммит `3e954cf`), с локальными исправлениями по методичке. В отдельном окружении выполнена установка пакета в editable-режиме (`--no-build-isolation --no-deps`, с уже установленными setuptools и wheel). Следующая проверка импорта прошла:

```bash
python -c "from playlistcli.factories import create_genre_filter; from playlistcli import __version__; print('Import OK, version:', __version__)"
```

```text
Import OK, version: 1.0.0
```

После установки успешно пройден 21 тест. Скрипт `examples/demo_usage.sh` и демонстрация ЛР №11 `python fixed_playlist.py` завершились с кодом 0. Установка pytest из сети для этой контрольной проверки не требовалась. Проверены также команды `cProfile` и `timeit` из README. Проверка проводилась на Linux, не на Windows.

## 8. Git и публикация

Репозиторий публичный. Ветки `feature/refactoring` и `feature/cli` созданы и слиты в `main`. На момент проверки 20.12.2026 опубликовано 19 коммитов. Обе feature-ветки не содержат коммитов, отсутствующих в `main` (ahead = 0). `.gitignore` исключает кэш Python, виртуальные окружения, журналы и выходные данные. Входной JSON и лицензия MIT находятся в репозитории.

Команда для получения истории:

```bash
git log --graph --oneline --all
```

Вывод, сохранённый после завершения основных этапов ЛР №10 12.12.2026 (до последующих изменений ЛР №11):

```text
* 2ae082d docs: add repository link
* ad5a386 docs: add usage examples and argument reference
*   54e9d06 merge: complete CLI implementation
|\  
| * d3e852d refactor: move statistics into analyzer module
| * cb63e33 feat: implement file IO and error handling
| * cee3951 chore: add sample playlist data
| * 865c569 feat: add CLI interface with argparse
|/  
*   0828a58 merge: complete refactoring
|\  
| * db68119 test: add smoke tests for all modules
| * 1e99bc5 refactor: split LR8 code into modular package
|/  
* e54a00f chore: initialize project with gitignore and license
```

![Граф коммитов после слияния CLI](screenshots/git-merge.png)

Первоначальные скриншоты подтверждают проверки от 12.12.2026. По состоянию на 20.12.2026 в GitHub также проверены восемь последующих коммитов (список, не граф):

```text
3e954cf Merge branch 'main' of https://github.com/vx-rncrn/playlist-cli
11f57d1 merge: complete lab 11
96a35f1 docs: update README and add profiling report
863c58d fix: correct 7 bugs and add debugging report and tests
18493cd refactor: replace all print() with logging calls
169fab9 feat: add logging module with console and file output
524a850 Update README.md
690760b docs: add laboratory report
```

Среди последующих коммитов есть `Update README.md`, который не соответствует формату Conventional Commits; старая история не изменена. Актуальные результаты после исправлений приведены текстом в разделах 3–7. Исправления находятся в проверенной локальной копии; после публикации нужно обновить вывод `git log --graph --oneline --all` и повторить запуск из нового клона.

## Вывод

Исходный код ЛР №8 разделён на модули. Реализованы три режима CLI, три специфичных параметра, чтение и запись JSON через `pathlib`, обработка ошибок с кодами завершения и логирование. Все тесты (21) и обязательные сценарии запуска прошли успешно в проверенной локальной копии.
