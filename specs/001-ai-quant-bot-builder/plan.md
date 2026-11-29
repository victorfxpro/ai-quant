# Implementation Plan: Personal AI Quant Trading MVP

**Branch**: `[001-ai-quant-bot-builder]` | **Date**: 2026-11-13 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/001-ai-quant-bot-builder/spec.md`

## Summary

Build a local-first single-user AI quant trading MVP that lets one personal user configure market
providers, create and validate no-code strategies, generate strategies with AI, run backtests,
run optimization and walk-forward analysis, and operate paper trading bots without any live
trading, authentication, payments, or multi-user features.

The technical approach uses a monorepo with a Next.js App Router frontend and a FastAPI backend,
SQLite local persistence, a provider-adapter architecture for market data, a strict versioned
strategy schema shared across builder, AI, analysis, and paper trading workflows, and a simple
local background worker for scheduled paper bot evaluation. The design prioritizes fast MVP
construction while keeping strategy, provider, risk, and simulation boundaries extensible.

## Technical Context

**Language/Version**: Python 3.12 for backend services; TypeScript 5.x with Node.js 22 LTS for frontend

**Primary Dependencies**: FastAPI, Pydantic, SQLAlchemy, Alembic, pandas, numpy, pandas-ta,
Next.js App Router, React, Tailwind CSS, TradingView Lightweight Charts, Recharts, an OpenAI-compatible HTTP client
(using OpenRouter as the selected MVP provider surface), yfinance, ccxt, Twelve Data or Alpha Vantage adapter client,
pytest, httpx, Playwright or frontend test runner, local scheduler/worker utilities

**Storage**: SQLite for all MVP persistence; local `.env` files and local settings storage for provider/API configuration;
local file exports for strategy import/export

**Testing**: pytest for backend unit/integration/API smoke tests; schema validation tests; provider mock tests;
engine and risk tests; frontend component/page tests; end-to-end smoke coverage for critical local workflows

**Target Platform**: Local desktop or laptop development and runtime on Windows/macOS/Linux with a browser-based UI

**Project Type**: Monorepo web application with separate frontend and backend applications plus local worker behavior

**Performance Goals**: Provider search and market preview responses should return within 2 seconds for typical local queries;
single-asset backtests over a one-year daily dataset should complete within 10 seconds on a typical local development machine;
multi-asset portfolio backtests over moderate MVP-sized datasets should complete within 30 seconds; paper bot scheduling
should execute each evaluation cycle within its configured interval for one-user local workloads without cloud orchestration

**Constraints**: Local-first only; no authentication or user tables; no live broker execution; no user_id or tenant_id fields;
mandatory risk disclaimers on risky surfaces; candle-by-candle simulation with no lookahead bias; AI advisory only;
API keys only in local environment or local settings; architecture must remain provider-extensible

**Scale/Scope**: One local user, one monorepo, ~18 backend persistence domains, ~18 frontend routes,
multiple market types, several provider adapters, one strict strategy schema, one shared risk engine,
and one local background worker for MVP paper trading

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Pre-Research Gate
- **Local-first single-user MVP**: PASS — all architecture decisions target one local user and local persistence only.
- **No authentication or multi-tenancy**: PASS — plan excludes login, signup, roles, payments, users table,
  and all user_id, tenant_id, or organization_id fields.
- **Simulation-only trading**: PASS — paper trading is simulated only and live broker execution remains out of scope.
- **AI advisory only**: PASS — AI endpoints generate/explain/improve strategies but cannot autonomously control bots.
- **Provider-adapter architecture**: PASS — common interface and adapter isolation are explicit core design rules.
- **Unified market model**: PASS — normalized market symbol model spans all supported market types.
- **Versioned strategy schema**: PASS — builder, AI, analysis, and paper trading all depend on strict schema validation.
- **Backtesting and optimization integrity**: PASS — no-lookahead, slippage/fees/spread modeling, and overfitting warnings are required.
- **Risk engine enforcement**: PASS — shared risk checks are required before simulated orders in backtesting and paper trading.
- **Local persistence and secret safety**: PASS — SQLite and local-only secrets handling are explicit.
- **Testing expectations and disclaimers**: PASS — tests and warnings are planned as first-class deliverables.

### Post-Design Gate Re-Check
- **Research artifacts**: PASS — [research.md](./research.md) resolves core technical decisions without violating constitution constraints.
- **Data model**: PASS — [data-model.md](./data-model.md) contains no user or tenant entities and preserves local-only scope.
- **Contracts**: PASS — [openapi.yaml](./contracts/openapi.yaml) exposes only local MVP-safe routes and no live-trading actions.
- **Quickstart**: PASS — [quickstart.md](./quickstart.md) validates only simulation and local workflows.

## Project Structure

### Documentation (this feature)

```text
specs/001-ai-quant-bot-builder/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── openapi.yaml
└── tasks.md
```

### Source Code (repository root)

```text
frontend/
├── app/
│   ├── page.tsx
│   ├── markets/
│   ├── strategies/
│   │   ├── page.tsx
│   │   ├── new/
│   │   └── [id]/
│   ├── ai-builder/
│   ├── backtests/
│   │   ├── page.tsx
│   │   ├── new/
│   │   └── [id]/
│   ├── optimization/
│   │   ├── page.tsx
│   │   └── [id]/
│   ├── walk-forward/
│   │   ├── page.tsx
│   │   └── [id]/
│   ├── paper-trading/
│   │   ├── page.tsx
│   │   └── bots/[id]/
│   ├── portfolio/
│   ├── orders/
│   ├── positions/
│   ├── logs/
│   └── settings/
│       ├── page.tsx
│       └── providers/
├── components/
│   ├── layout/
│   ├── disclaimers/
│   ├── badges/
│   ├── markets/
│   ├── strategy-builder/
│   ├── ai-builder/
│   ├── backtests/
│   ├── optimization/
│   ├── walk-forward/
│   ├── paper-trading/
│   ├── portfolio/
│   └── tables/
├── lib/
│   ├── api/
│   ├── schemas/
│   ├── constants/
│   └── utils/
└── tests/
    ├── components/
    ├── pages/
    └── e2e/

backend/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── models/
│   ├── schemas/
│   ├── routes/
│   ├── services/
│   ├── providers/
│   ├── engine/
│   ├── ai/
│   ├── backtesting/
│   ├── paper_trading/
│   ├── optimization/
│   ├── risk/
│   └── utils/
├── alembic/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── contract/
│   └── smoke/
└── scripts/
    └── worker/

docs/
├── architecture/
└── api/

scripts/
├── dev/
├── db/
└── seed/
```

**Structure Decision**: Use a monorepo with top-level [frontend/](C:/Users/PC/Desktop/ai-quant/frontend),
[backend/](C:/Users/PC/Desktop/ai-quant/backend), [specs/](C:/Users/PC/Desktop/ai-quant/specs),
[docs/](C:/Users/PC/Desktop/ai-quant/docs), and [scripts/](C:/Users/PC/Desktop/ai-quant/scripts).
This best matches the requested architecture, preserves independent frontend and backend iteration,
and keeps local setup simple for an MVP.

## Implementation Phases

### Phase 0: Research and design baseline
- Complete architecture, persistence, API, and validation decisions.
- Produce the shared artifacts: [research.md](./research.md), [data-model.md](./data-model.md),
  [openapi.yaml](./contracts/openapi.yaml), and [quickstart.md](./quickstart.md).
- Lock constitution-sensitive rules before implementation: no auth, no live trading, no user_id fields,
  mandatory disclaimers, shared risk enforcement.

### Phase 1: Backend foundation and local runtime
- Scaffold FastAPI app, config, database session management, Alembic migrations, and health/settings routes.
- Create core SQLAlchemy models for settings, providers, strategies, versions, and analysis run tracking.
- Add `.env.example`, local config loading, and secret-safe provider settings handling.
- Establish test harnesses and mock provider infrastructure.

### Phase 2: Market provider layer and unified symbol services
- Implement the `MarketDataProvider` interface and adapter registry.
- Deliver `MockProvider` first for deterministic tests, then `YFinanceProvider`, `CCXTProvider`, and
  one forex/supplementary provider adapter; add `PolygonProvider` as placeholder integration surface.
- Define non-live future broker-compatible adapter contracts for options and stock account extensibility,
  with placeholder capability surfaces only and no order-execution support in MVP.
- Build symbol search, metadata normalization, OHLCV retrieval, latest price lookup, and market capability reporting.
- Add market preview routes and caching rules.

### Phase 3: Strategy schema, builder contracts, and validation
- Define strict versioned strategy JSON schema and frontend/backend shared validation rules.
- Implement strategy CRUD, duplicate, export, import, and validation endpoints.
- Build frontend strategy builder primitives: `StrategyBuilder`, `RuleGroupBuilder`, `ConditionBuilder`,
  `IndicatorSelector`, `RiskConfigForm`, `PortfolioConfigForm`, `TimeframeSelect`, and `StrategyJsonViewer`.
- Ensure every strategy flow remains no-code first and blocks downstream execution for invalid payloads.

### Phase 4: AI-assisted strategy workflows
- Implement AI endpoints for generation, explanation, improvement suggestions, and variants using an OpenAI-compatible API surface,
  with OpenRouter selected as the MVP provider implementation.
- Add schema validation and warning pipelines around all AI outputs.
- Build `AIChatBuilder` and associated review flows so AI outputs are visible, explainable, and explicitly user-confirmed before save.
- Enforce the rule that AI cannot start, stop, or modify paper bots autonomously.

### Phase 5: Backtesting engine and results experience
- Implement candle-by-candle simulation engine, condition evaluation, indicator pipeline, order simulation,
  fees/slippage/spread modeling, risk gates, and history tracking.
- Build performance metric calculation and report persistence.
- Deliver backtest API flows plus frontend run form, metrics cards, equity curve chart, drawdown chart,
  trade table, and detailed result screens.
- Validate no-lookahead and no future-data leakage with dedicated tests.

### Phase 6: Optimization and walk-forward analysis
- Implement parameter discovery from strategy JSON, grid search, random search, train/test split support,
  walk-forward segmentation, ranking metrics, and overfitting warnings.
- Reuse backtest engine outputs wherever possible to reduce divergence.
- Deliver optimization and walk-forward result views with explicit out-of-sample comparisons.

### Phase 7: Paper trading simulator and local worker
- Implement paper accounts, paper bots, scheduled evaluation loop, simulated orders/fills, positions,
  realized/unrealized PnL, and bot logging.
- Add bot lifecycle controls: start, pause, resume, stop, and manual close simulation.
- Enforce shared risk checks before every simulated order.
- Surface bot monitoring pages, orders/positions/logs views, and reusable risk disclaimers.

### Phase 8: Hardening, UX consistency, and MVP validation
- Add route-level and component-level disclaimer coverage across AI, backtests, optimization,
  walk-forward, and paper trading screens.
- Complete API smoke tests, strategy schema tests, condition and indicator tests, provider mock tests,
  backtesting tests, risk tests, AI JSON validation tests, and paper trading lifecycle tests.
- Run end-to-end quickstart scenarios from [quickstart.md](./quickstart.md).
- Defer any live trading, auth, subscriptions, or multi-user expansion to future major feature work.

## Cross-Cutting Design Decisions

### Provider Adapter Architecture
- Define a common `MarketDataProvider` interface with `search_symbols`, `get_symbol_metadata`,
  `get_ohlcv`, `get_latest_price`, `get_supported_timeframes`, and `get_supported_markets`.
- Use capability reporting to guard unsupported market/timeframe combinations before analysis or bot runs.
- Keep provider normalization logic outside backtesting and paper trading engines.

### Strategy and Validation Architecture
- Treat the strategy schema as the contract shared by builder UI, AI generation, persistence,
  backtesting, optimization, walk-forward analysis, and paper bots.
- Perform validation before save, backtest, optimization, walk-forward execution, and paper bot start.
- Track strategy versions explicitly so results and bots reference immutable strategy snapshots.

### Simulation and Risk Architecture
- Keep condition evaluation, indicator calculation, and risk enforcement in reusable backend domains.
- Reuse shared risk logic for both backtesting and paper trading to reduce behavioral drift.
- Persist orders, signals, trades, and bot logs for auditability and debugging.

### Frontend Experience Architecture
- Use reusable shell, navigation, badges, disclaimers, charts, forms, and data tables to keep MVP delivery fast.
- Make risky workflows explicit and reviewable rather than hidden behind automation.
- Prefer page slices that can be validated independently: provider setup, strategy builder, AI builder,
  backtests, optimization, walk-forward, and paper trading dashboards.

## Complexity Tracking

No constitution violations or exceptional complexity justifications are required at this stage.
