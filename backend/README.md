# WhatsApp Clone Backend

This backend is the RBAC-ready foundation for a WhatsApp-inspired real-time messaging application.

## Tech stack

- Python 3.12+
- FastAPI
- SQLAlchemy 2.x
- MySQL
- Alembic
- Pydantic v2
- pydantic-settings
- pytest

## Project structure

- `app/core/` — configuration, DB, logging
- `app/dependencies/` — auth and permission dependency placeholders
- `app/permissions/` — platform roles and permission registry
- `app/routes/` — FastAPI routes
- `app/utils/` — reusable helpers
- `tests/` — application tests

## Environment setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and update values.

## Run the app

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Run tests

```bash
pytest -q
```

## Health check

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{"status": "ok"}
```

## Notes

This phase intentionally does not implement authentication, JWT, user registration, messaging, or websockets. The project is prepared for those layers to be added cleanly with RBAC and resource-level authorization in mind.
