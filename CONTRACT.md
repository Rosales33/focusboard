# Contrato compartido

## Modelos principales

- `User`: `id`, `display_name`, `email`, `password_hash`, `created_at`
- `Task`: `id`, `user_id`, `title`, `description`, `priority`, `status`, `due_date`, `created_at`, `updated_at`, `completed_at`

## Enums

- `priority`: `low`, `medium`, `high`
- `status`: `pending`, `in_progress`, `completed`

## Endpoints

### Auth

- `POST /auth/signup`
- `POST /auth/login`
- `GET /auth/me`

### Tasks

- `POST /tasks`
- `GET /tasks`
- `GET /tasks/{task_id}`
- `PATCH /tasks/{task_id}`
- `DELETE /tasks/{task_id}`

### Stats

- `GET /stats/today`

## Payloads request/response

### `POST /auth/signup`

Request:

```json
{
  "display_name": "Ada",
  "email": "ada@example.com",
  "password": "strong-password"
}
```

Response:

```json
{
  "id": 1,
  "display_name": "Ada",
  "email": "ada@example.com",
  "created_at": "2026-03-25T10:00:00Z"
}
```

### `POST /auth/login`

Request:

```json
{
  "email": "ada@example.com",
  "password": "strong-password"
}
```

Response:

```json
{
  "access_token": "jwt",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "display_name": "Ada",
    "email": "ada@example.com",
    "created_at": "2026-03-25T10:00:00Z"
  }
}
```

### `GET /auth/me`

Response:

```json
{
  "id": 1,
  "display_name": "Ada",
  "email": "ada@example.com",
  "created_at": "2026-03-25T10:00:00Z"
}
```

### `POST /tasks`, `GET /tasks`, `GET /tasks/{task_id}`, `PATCH /tasks/{task_id}`

Task payload:

```json
{
  "id": 1,
  "user_id": 1,
  "title": "Plan daily focus",
  "description": "Prepare three priorities",
  "priority": "high",
  "status": "in_progress",
  "due_date": "2026-03-25",
  "created_at": "2026-03-25T10:00:00Z",
  "updated_at": "2026-03-25T10:30:00Z",
  "completed_at": null
}
```

Create request:

```json
{
  "title": "Plan daily focus",
  "description": "Prepare three priorities",
  "priority": "high",
  "status": "pending",
  "due_date": "2026-03-25"
}
```

Patch request:

```json
{
  "title": "Plan daily focus",
  "description": "Prepare three priorities",
  "priority": "medium",
  "status": "completed",
  "due_date": "2026-03-26"
}
```

### `DELETE /tasks/{task_id}`

Response: `204 No Content`

### `GET /stats/today`

Response:

```json
{
  "pending_tasks": 3,
  "overdue_tasks": 1,
  "completed_today": 2,
  "active_tasks": 4
}
```

## Estrategia de autenticación

- JWT bearer token con expiración configurable.
- Login con email y password.
- Passwords hasheadas con `pwdlib`.
- El frontend persiste `access_token` y datos mínimos del usuario en un archivo local para desarrollo.
- Todas las rutas de tareas y estadísticas requieren usuario autenticado.

## Estructura de carpetas

```text
FocusBoard/
  CONTRACT.md
  README.md
  .env.example
  .gitignore
  backend/
  frontend/
```
