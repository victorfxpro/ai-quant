# Troubleshooting

## Backend issues

- Recreate `backend/.venv` if imports fail.
- Run backend smoke tests with `python -m pytest tests/smoke/test_health.py`.

## Frontend issues

- Run `npm install` in `frontend/`.
- Run `npm test` to validate smoke coverage.

## Data issues

- Delete the local SQLite file if you need a clean MVP state.
- Re-run Alembic migrations after schema changes.
