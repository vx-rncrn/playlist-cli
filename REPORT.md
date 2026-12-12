# Отчёт по лабораторной работе № 10

Проект: Playlist Manager CLI

Вариант ЛР № 8: Closure_5

Группа: ИТ-3

Дата проверки: 12.12.2026

Репозиторий: https://github.com/vx-rncrn/playlist-cli

## 1. Предметная область и формат данных

Консольная программа обрабатывает музыкальные плейлисты: фильтрует треки по жанру, длительности и BPM, выполняет анализ и выводит статистику. Используется JSON, поскольку он позволяет хранить список треков с несколькими именованными характеристиками.

Пример входных данных (`data/input.json`):

```json
[
    {"title": "Track A", "genre": "Rock", "duration": 180, "bpm": 120}
]
```

Код ЛР № 8 разделён на модули `factories`, `decorators`, `analyzers`, `pipeline`. Точка входа — `main.py`.

## 2. Аргументы CLI

| Аргумент | Назначение |
|---|---|
| `-h`, `--help` | Вывести справку |
| `-i`, `--input` | Входной JSON-файл |
| `-o`, `--output` | Выходной JSON-файл |
| `-m`, `--mode` | Режим `process`, `analyze` или `stats` |
| `-v`, `--verbose` | Подробный вывод |
| `--genre` | Фильтр по жанру |
| `--max-seconds` | Максимальная длительность трека в секундах |
| `--bpm` | Нижняя и верхняя границы BPM |

## 3. Проверка запуска

```powershell
python main.py --help
python main.py -i data/input.json -o data/output.json -m process
python main.py -i data/input.json -m analyze
python main.py -i data/input.json -m stats
python main.py -i data/input.json -o data/output.json -m process --genre Rock
python main.py -i data/input.json -o data/output.json -m process --max-seconds 200 --bpm 90 130 -v
```

В режиме `process` результат сохранён в `data/output.json`. В режиме `analyze` выведено количество треков — 5. В режиме `stats` получен следующий результат:

```text
Tracks: 5
Genres: ['Pop', 'Rap', 'Rock']
Total duration: 980
Average BPM: 112.0
```

При совместной фильтрации по длительности и BPM остались Track A и Track C.

![Проверка фильтров](screenshots/filters.png)

## 4. Модульные тесты

Команда `python -m unittest discover tests -v`. Результат:

```text
test_filter (test_analyzers.TestPlaylist.test_filter) ... ok
test_history (test_analyzers.TestPlaylist.test_history) ... ok
test_len (test_analyzers.TestPlaylist.test_len) ... ok
test_str (test_analyzers.TestPlaylist.test_str) ... ok
test_count (test_decorators.TestDecorators.test_count) ... ok
test_log (test_decorators.TestDecorators.test_log) ... double (5,) {} 10
ok
test_retry (test_decorators.TestDecorators.test_retry) ... ok
test_bpm (test_factories.TestFactories.test_bpm) ... ok
test_duration (test_factories.TestFactories.test_duration) ... ok
test_genre (test_factories.TestFactories.test_genre) ... ok
test_pipeline (test_factories.TestFactories.test_pipeline) ... ok
test_iter (test_pipeline.TestPipeline.test_iter) ... ok
test_len (test_pipeline.TestPipeline.test_len) ... ok
test_process (test_pipeline.TestPipeline.test_process) ... filter_genre [{'genre': 'Rock'}]
ok

----------------------------------------------------------------------
Ran 14 tests in 0.012s

OK
```

При проверке клонированной версии через `python -m pytest -q` получен результат `14 passed in 0.03s`.

## 5. Проверка обработки ошибок

Коды выхода проверялись командой `$LASTEXITCODE` после каждого запуска в PowerShell.

| Сценарий | Команда | Сообщение | Ожидаемый код | Фактический код |
|---|---|---|---:|---:|
| Несуществующий файл | `python main.py -i data/missing.json -m stats` | `Error: cannot read data\missing.json` | 1 | 1 |
| Каталог вместо файла | `python main.py -i data/ -m stats` | `Error: cannot read data` | 1 | 1 |
| Некорректный JSON | `python main.py -i data/broken.json -m stats` | `Error: invalid JSON format` | 3 | 3 |
| Пустой файл | `python main.py -i data/empty.json -m stats` | `Warning: empty file` | 0 | 0 |
| Ошибка записи (каталог вместо выходного файла) | `python main.py -i data/input.json -o data/ -m process` | `Error: cannot write data` | 2 | 2 |

Файлы `broken.json` и `empty.json` были созданы для проверки и удалены после неё. Ошибка записи воспроизведена передачей каталога вместо файла; отказ в доступе из-за разрешений файловой системы отдельно не проверялся.

![Несуществующий файл и некорректный JSON](screenshots/errors.png)

![Unittest, остальные сценарии и журнал](screenshots/unittest-errors-log.png)

## 6. Журнал работы

Последние 10 строк `data/app.log` после проверок (`Get-Content data/app.log -Tail 10`):

```text
[2026-12-12 15:36:02] [INFO] Filters: []
[2026-12-12 15:36:02] [INFO] Mode: stats
[2026-12-12 15:36:02] [INFO] Processing completed
[2026-12-12 15:36:02] [INFO] Application finished
[2026-12-12 15:36:08] [INFO] Application started
[2026-12-12 15:36:08] [INFO] Arguments: Namespace(input='data/input.json', output='data/', mode='process', verbose=False, genre=None, max_seconds=None, bpm=None)
[2026-12-12 15:36:08] [INFO] Loaded 5 tracks
[2026-12-12 15:36:08] [INFO] Filters: []
[2026-12-12 15:36:08] [INFO] Mode: process
[2026-12-12 15:36:08] [ERROR] Output file error
```

## 7. Проверка после клонирования

```powershell
git clone -b main https://github.com/vx-rncrn/playlist-cli.git playlist-check
cd playlist-check
python -m pip install -r requirements.txt
python -m pytest -q
python main.py -i data/input.json -m stats
```

Репозиторий успешно клонирован в отдельную папку, зависимости доступны, все 14 тестов прошли, статистика совпала с результатом в исходном проекте.

![Проверка после клонирования](screenshots/clone-check.png)

## 8. Git и публикация

Созданы ветки `feature/refactoring` и `feature/cli`, обе объединены с `main`. Изменения опубликованы через `git push` по этапам.

![Граф коммитов после слияния CLI](screenshots/git-merge.png)

## История коммитов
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
