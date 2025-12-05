# FastAPI Todo Backend

A lightweight Todo backend built with FastAPI that persists data to a JSON file. Includes CRUD endpoints, simple CORS configuration, and seed data for quick demos.

## Tech Stack

- FastAPI
- Pydantic
- Uvicorn (ASGI server)
- JSON file storage (no external DB)

## Project Structure

```text
fastapibackend/
├─ app/
│  ├─ main.py          # FastAPI app and CRUD routes
│  ├─ todo.json        # Seed data and lightweight storage
│  └─ settings.json    # Reserved for future config
└─ venv/               # (optional) local virtual environment
```

## Quick Start

1. Create and activate a virtualenv (optional but recommended):

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

2. Install dependencies:

    ```bash
    pip install fastapi uvicorn
    ```

3. Run the API from the project root:

    ```bash
    uvicorn app.main:app --reload --port 8000
    ```

4. Open docs: <http://127.0.0.1:8000/docs>

## Configuration

- CORS is currently set to allow all origins. Adjust `allow_origins` in `app/main.py` as needed.
- Data is stored in `app/todo.json`. The API reads/writes this file on each request.

## API Endpoints

### List todos

`GET /`

```bash
curl http://127.0.0.1:8000/
```

### Create todo

`POST /`

```bash
curl -X POST http://127.0.0.1:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Write tests",
    "description": "Cover CRUD endpoints",
    "completed": false,
    "priority": "high",
    "due_date": "2025-12-15"
  }'
```

### Partial update

`PATCH /{id}`

```bash
curl -X PATCH http://127.0.0.1:8000/3 \
  -H "Content-Type: application/json" \
  -d '{ "completed": true, "priority": "medium" }'
```

### Delete

`DELETE /{id}`

```bash
curl -X DELETE http://127.0.0.1:8000/5
```

## Data Notes

- `id` is auto-incremented on creation.
- `created_at` is set automatically to ISO 8601 in UTC when a todo is added.
- The provided `app/todo.json` includes 10 sample, meaningful todos in English.

## Running in Production

- Use `uvicorn app.main:app --host 0.0.0.0 --port 8000` behind a reverse proxy (e.g., Nginx, Caddy) or run with a process manager (e.g., systemd, supervisord).
- Consider moving storage to a proper database (e.g., Postgres, SQLite) for concurrency and durability.

## Contribution

Feel free to fork and extend. Suggestions: add authentication, move storage to a DB, and add pagination/filters.
