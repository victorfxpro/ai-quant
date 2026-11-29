# AI Quant MVP

Local-first single-user AI quant trading MVP.

## Workspace layout

- `backend/` FastAPI backend
- `frontend/` Next.js frontend
- `specs/` Spec Kit artifacts
- `docs/` project documentation
- `scripts/` local run and verification scripts

## Local startup

### Backend

```powershell
./scripts/dev/run_backend.ps1
```

### Frontend

```powershell
./scripts/dev/run_frontend.ps1
```

### Both

```powershell
./scripts/dev/run_all.ps1
```

## Validation

```powershell
./scripts/dev/verify_backend.ps1
./scripts/dev/verify_frontend.ps1
```

## Documentation

- See [setup.md](./docs/setup.md) for local environment setup.
- See [providers.md](./docs/providers.md) for provider configuration guidance.
- See [strategy-schema.md](./docs/strategy-schema.md) for strategy JSON notes.
- See [backtesting.md](./docs/backtesting.md) and [paper-trading.md](./docs/paper-trading.md) for MVP simulation limitations.
- See [portfolio.md](./docs/portfolio.md) for derived portfolio-state notes.
- See [safety.md](./docs/safety.md) for mandatory risk disclaimer language.
- See [demo-workflow.md](./docs/demo-workflow.md) for a guided MVP walkthrough.
- See [troubleshooting.md](./docs/troubleshooting.md) for common setup and runtime issues.
