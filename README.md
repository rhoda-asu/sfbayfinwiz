# Banking App Starter (FastAPI + Postgres)

A minimal, secure-by-default scaffold for a banking-style backend: FastAPI, SQLAlchemy, JWT auth hooks, and CI.
You can run locally with Docker or `uvicorn`.

## Features
- FastAPI structure with routers (`/health`, `/accounts`, `/transactions`).
- SQLAlchemy models for `User`, `Account`, `Transaction`, `LedgerEntry` (double-entry compatible).
- Idempotent transaction creation via `Idempotency-Key` header.
- Pydantic settings via environment variables.
- Dockerfile + docker-compose (Postgres + app).
- GitHub Actions CI (lint + tests).
- Basic test example with `pytest`.

## Quickstart

### 1) Local (no Docker)
Create a virtualenv and install deps:
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

### 2) Docker Compose
```bash
cp .env.example .env
docker compose up --build
```

API docs at http://localhost:8000/docs

### 3) Push to GitHub
```bash
git init
git add .
git commit -m "chore: bootstrap banking app starter"
# If you have GitHub CLI:
gh repo create banking-app-starter --source=. --public --push
# Or manually create a repo on GitHub, then:
git remote add origin <your-repo-url>
git push -u origin main
```

## ENV
See `.env.example` for configuration. Secrets should be stored in env/CI secrets, not committed.
