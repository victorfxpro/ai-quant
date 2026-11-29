# Setup Guide

## Prerequisites

- Python 3.15+
- Node.js 22+
- npm 10+

## Backend Setup

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install fastapi uvicorn pydantic-settings sqlalchemy alembic pytest httpx
```

## Frontend Setup

```powershell
cd frontend
npm install
```

## Local Run

```powershell
./scripts/dev/run_backend.ps1
./scripts/dev/run_frontend.ps1
```
