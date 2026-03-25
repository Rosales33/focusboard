# FocusBoard

FocusBoard is a local-first personal task manager with JWT authentication, a FastAPI backend, and a Flet-only frontend. It is designed around daily focus: each user manages only their own tasks, filters work by priority and status, and sees a compact daily summary.

## Contrato compartido

### Modelos principales

- `User`: `id`, `display_name`, `email`, `password_hash`, `created_at`
- `Task`: `id`, `user_id`, `title`, `description`, `priority`, `status`, `due_date`, `created_at`, `updated_at`, `completed_at`

### Enums

- `priority`: `low | medium | high`
- `status`: `pending | in_progress | completed`

### Endpoints

- `POST /auth/signup`
- `POST /auth/login`
- `GET /auth/me`
- `POST /tasks`
- `GET /tasks`
- `GET /tasks/{task_id}`
- `PATCH /tasks/{task_id}`
- `DELETE /tasks/{task_id}`
- `GET /stats/today`

### Payloads request/response

- `POST /auth/signup` request: `display_name`, `email`, `password`
- `POST /auth/signup` response: `id`, `display_name`, `email`, `created_at`
- `POST /auth/login` request: `email`, `password`
- `POST /auth/login` response: `access_token`, `token_type`, `user`
- `GET /auth/me` response: `id`, `display_name`, `email`, `created_at`
- `Task` response: `id`, `user_id`, `title`, `description`, `priority`, `status`, `due_date`, `created_at`, `updated_at`, `completed_at`
- `GET /stats/today` response: `pending_tasks`, `overdue_tasks`, `completed_today`, `active_tasks`

### Estrategia de autenticación

- JWT bearer tokens with configurable expiration
- Password hashing through `pwdlib`
- Auth-protected task and stats endpoints
- Frontend session persistence through a local JSON file for development

### Estructura de carpetas

```text
FocusBoard/
  .env.example
  .gitignore
  CONTRACT.md
  README.md
  backend/
    alembic/
    app/
    tests/
    alembic.ini
    main.py
    pyproject.toml
  frontend/
    app/
    main.py
    pyproject.toml
```

## Stack

- Python 3.12+
- FastAPI
- SQLAlchemy 2.0
- SQLite
- Pydantic v2
- Alembic
- JWT with `pyjwt`
- `pwdlib`
- Pytest
- Ruff
- Flet
- `uv`

## Project structure

```text
.
|-- .env.example
|-- .gitignore
|-- CONTRACT.md
|-- README.md
|-- backend
|   |-- alembic
|   |   |-- env.py
|   |   |-- script.py.mako
|   |   `-- versions/0001_initial.py
|   |-- alembic.ini
|   |-- app
|   |   |-- api
|   |   |-- core
|   |   |-- db
|   |   |-- models
|   |   |-- repositories
|   |   |-- schemas
|   |   |-- services
|   |   `-- main.py
|   |-- main.py
|   |-- pyproject.toml
|   `-- tests
`-- frontend
    |-- app
    |   |-- components
    |   |-- services
    |   |-- state
    |   |-- utils
    |   |-- views
    |   `-- main.py
    |-- main.py
    `-- pyproject.toml
```

## Setup

1. Copy the environment template for the backend:

```bash
cp .env.example backend/.env
```

2. Create the backend virtual environment and install dependencies:

```bash
cd backend
uv sync --dev
```

3. Create the frontend virtual environment and install dependencies:

```bash
cd ../frontend
uv sync --dev
```

## Quick start para un companero

Si alguien clona el repo desde cero, estos son los pasos minimos:

```bash
git clone https://github.com/Rosales33/focusboard.git
cd focusboard
cp .env.example backend/.env

cd backend
uv sync --dev
uv run alembic upgrade head
uv run uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

En otra terminal:

```bash
cd focusboard/frontend
uv sync --dev
uv run python main.py
```

Requisitos locales:

- Python 3.12+
- `uv` instalado

## Run backend

From the `backend/` directory:

```bash
uv run alembic upgrade head
uv run uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Alternative entrypoint:

```bash
uv run python main.py
```

## Run frontend

From the `frontend/` directory:

```bash
uv run python main.py
```

The frontend expects the backend at `http://127.0.0.1:8000` by default.

## Run migrations

From the `backend/` directory:

```bash
uv run alembic upgrade head
uv run alembic downgrade -1
```

## Run tests

From the `backend/` directory:

```bash
uv run pytest -q
```

Optional linting:

```bash
uv run ruff check .
```

## Functional coverage

- Signup, login, logout, and authenticated profile fetch
- CRUD for user-owned tasks
- Priority and status management
- Completion timestamps managed automatically
- Optional due dates
- Task filtering by status and priority
- Daily stats summary
- Session persistence in the Flet client

## Future improvements

- Pagination and search for larger task lists
- Token refresh and optional remember-me behavior
- Better date pickers and richer task sorting in Flet
- Docker and CI workflows as an optional extra
- Password reset and email verification
