# Vector Editor CLI

![Скриншот приложения](assets/screenshot.png)

Простой векторный редактор с интерфейсом командной строки (CLI) для работы с базовыми геометрическими фигурами.

## Описание проекта

Проект позволяет создавать, просматривать и удалять базовые геометрические фигуры (точки, линии, круги, квадраты, прямоугольники, овалы) через командную строку. Состояние редактора (созданные фигуры) сохраняется между запусками в локальном файле `data.json`.

Проект написан на Python с использованием библиотеки `typer` для построения CLI-интерфейса.

## Требования

- Python 3.10 или выше

## Установка локально

1. Клонируйте репозиторий или скачайте исходный код:
   ```bash
   git clone <url_репозитория>
   cd test-vector-editor-cli
   ```

2. Создайте виртуальное окружение:
   ```bash
   python -m venv venv
   ```

3. Активируйте виртуальное окружение:
   - На Windows:
     ```bash
     venv\Scripts\activate
     ```
   - На macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

## Сборка и запуск через Docker

1. Убедитесь, что у вас установлен [Docker](https://www.docker.com/).

2. Соберите Docker-образ:
   ```bash
   docker build -t vector-editor-cli .
   ```

3. Запустите контейнер (пример команды создания точки):
   ```bash
   docker run --rm -v $(pwd)/data.json:/app/data.json vector-editor-cli create-point 1.0 2.0
   ```
   > **Важно:** Флаг `-v $(pwd)/data.json:/app/data.json` (или `${PWD}` в зависимости от ОС) позволяет сохранять состояние редактора в локальный файл `data.json`, чтобы оно не терялось при остановке контейнера.

## Использование (Примеры команд)

Для запуска используйте команду `python -m src.cli`.

**Создание точки:**
```bash
python -m src.cli create-point 1.5 2.0
```

**Создание отрезка (линии):**
```bash
python -m src.cli create-line 0.0 0.0 5.0 5.0
```

**Создание круга:**
```bash
python -m src.cli create-circle 3.0 3.0 10.0
```

**Создание квадрата:**
```bash
python -m src.cli create-square 1.0 1.0 4.0
```

**Создание прямоугольника:**
```bash
python -m src.cli create-rectangle 1.0 1.0 5.0 3.0
```

**Создание овала:**
```bash
python -m src.cli create-oval 0.0 0.0 4.0 2.0
```

**Просмотр списка всех фигур:**
```bash
python -m src.cli list
```

**Удаление фигуры (по ID):**
*ID фигуры можно узнать с помощью команды `list`.*
```bash
python -m src.cli delete <shape_id>
```

**Удаление всех фигур (очистка холста):**
```bash
python -m src.cli clear
```

**Сохранение фигур в файл:**
```bash
python -m src.cli save backup.json
```

**Загрузка фигур из файла:**
```bash
python -m src.cli load backup.json
```

## Запуск тестов

Для запуска модульных тестов используется фреймворк `pytest`. Убедитесь, что виртуальное окружение активировано и зависимости установлены.

Выполните команду в корне проекта:
```bash
pytest tests/
```
