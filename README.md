# Task API

Небольшое асинхронное REST API для управления задачами.

## Стек

- Python 3.11+
- FastAPI
- PostgreSQL
- SQLAlchemy async
- asyncpg
- Alembic
- Pydantic
- Docker Compose
- Pytest

## Возможности

- `POST /tasks` - создать задачу.
- `GET /tasks` - получить список задач.
- `GET /tasks/{task_id}` - получить задачу по ID.
- `PATCH /tasks/{task_id}` - обновить задачу.
- `DELETE /tasks/{task_id}` - удалить задачу.

Для списка задач поддерживаются фильтрация и пагинация:

```text
GET /tasks?status=todo&limit=10&offset=0
```

Статусы задачи:

```text
todo
in_progress
done
```

## Переменные окружения

Пример есть в `.env.example`.

```env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@db:5432/tasks
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=tasks
```

`DATABASE_URL` используется приложением и Alembic для подключения к базе.

## Запуск через Docker Compose

```bash
cp .env.example .env
docker compose up --build
```

При старте контейнер приложения выполнит миграции:

```bash
alembic upgrade head
```

После запуска API будет доступно:

```text
http://localhost:8000
```

Swagger-документация:

```text
http://localhost:8000/docs
```

## Подготовка базы вручную

Если приложение запускается не через Docker Compose, сначала задайте `DATABASE_URL`,
потом выполните миграции:

```bash
alembic upgrade head
```

## Локальный запуск без Docker

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
set DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/tasks
alembic upgrade head
uvicorn app.main:app --reload
```

Для PowerShell:

```powershell
$env:DATABASE_URL="postgresql+asyncpg://postgres:postgres@localhost:5432/tasks"
uvicorn app.main:app --reload
```

## Тесты

```bash
pytest
```

В тестах используется отдельная in-memory SQLite база. Основное приложение при
запуске через Docker Compose использует PostgreSQL, как требуется в задании.

## Примеры запросов

Создать задачу:

```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Implement API\",\"description\":\"Create task endpoints\"}"
```

Получить список задач:

```bash
curl "http://localhost:8000/tasks?status=todo&limit=10&offset=0"
```

Получить задачу по ID:

```bash
curl http://localhost:8000/tasks/1
```

Обновить задачу:

```bash
curl -X PATCH http://localhost:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d "{\"status\":\"done\"}"
```

Удалить задачу:

```bash
curl -X DELETE http://localhost:8000/tasks/1
```
