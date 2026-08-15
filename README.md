# WhatsApp Clone

A full-stack WhatsApp-inspired messaging application built with React, TypeScript, Vite, FastAPI, SQLAlchemy, and MySQL.

## Repository structure

- `frontend/` — React + TypeScript + Vite app
- `backend/` — FastAPI + SQLAlchemy + Alembic app

## Prerequisites

- Node.js 18+
- Python 3.11+
- MySQL 8.0+

## Frontend setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at http://localhost:5173

## Backend setup

```bash
cd backend
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
# source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend will be available at http://localhost:8000

## MySQL setup

1. Install and start MySQL 8.
2. Create a database named `whatsapp_clone`.
3. Update the `DATABASE_URL` in `backend/.env` if needed.
4. Example:

```sql
CREATE DATABASE whatsapp_clone;
```

## Database migrations

```bash
cd backend
alembic revision --autogenerate -m "initial schema"
alembic upgrade head
```

## Health check

- Backend: http://localhost:8000/health

## Current phase

This repository is currently in the initial project setup phase. The next step is implementing the database models and authentication flow.
