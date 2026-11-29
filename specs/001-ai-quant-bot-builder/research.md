# Research: Personal AI Quant Trading MVP

## Decision: Monorepo with separate frontend and backend applications
- **Rationale**: The MVP requires a local-first web UI, a REST backend, and shared specification-driven artifacts. A monorepo with `frontend/`, `backend/`, `specs/`, `docs/`, and `scripts/` keeps implementation modular while preserving one local development workflow.
- **Alternatives considered**:
  - Single backend-rendered app: rejected because the no-code strategy builder, charts, and paper trading dashboards benefit from a richer client application boundary.
  - Multi-repository split: rejected because it adds coordination overhead for a single-user MVP.

## Decision: Next.js App Router frontend with shared component system
- **Rationale**: The feature requires many workflow-oriented pages, interactive builders, charting surfaces, and reusable disclaimers and data-display components. A route-driven frontend with an API client layer supports incremental MVP delivery by page and component slice.
- **Alternatives considered**:
  - Desktop-native shell first: rejected because the spec defines a web-style route structure and local browser-based development is faster for the MVP.
  - Backend templating UI: rejected because strategy building and chart-heavy workflows need richer client interactivity.

## Decision: FastAPI backend organized by domain modules
- **Rationale**: The backend must expose clear REST interfaces for settings, providers, strategies, AI, backtesting, optimization, walk-forward analysis, and paper trading. A domain-oriented module layout under `app/` keeps adapter, engine, risk, AI, and simulation logic isolated from route handlers.
- **Alternatives considered**:
  - Flat service module layout: rejected because the number of domains and simulation concerns would become harder to maintain.
  - Single monolithic engine package: rejected because provider, AI, and paper trading boundaries must remain explicit.

## Decision: SQLite as sole MVP datastore with SQLAlchemy and Alembic
- **Rationale**: The constitution requires local-only persistence and prohibits user and tenant modeling. SQLite supports local-first operation, while SQLAlchemy and Alembic provide schema control for strategy, analysis, and simulation records.
- **Alternatives considered**:
  - PostgreSQL: rejected because it adds unnecessary setup for a single-user local MVP.
  - File-only persistence without relational structure: rejected because backtests, orders, trades, versions, and bot logs require structured querying.

## Decision: Provider-adapter architecture with a common market data interface
- **Rationale**: The spec requires support for multiple market types and swappable providers without altering core strategy or simulation logic. A shared provider interface standardizes symbol search, metadata lookup, OHLCV retrieval, latest price retrieval, and capability reporting.
- **Alternatives considered**:
  - Provider-specific branches inside the engine: rejected because it would couple core trading behavior to vendor-specific APIs.
  - One universal API wrapper object without explicit capabilities: rejected because markets and timeframes vary significantly by provider.

## Decision: Unified market symbol model across all supported market types
- **Rationale**: Strategies, backtests, optimization runs, and paper bots need one normalized way to describe instruments, regardless of whether they are stocks, ETFs, crypto, forex, futures, commodities, indices, or options data.
- **Alternatives considered**:
  - Separate symbol schemas per market type: rejected because it complicates builder UX and cross-market backtesting.
  - Provider-native symbol passthrough only: rejected because it weakens portability and validation.

## Decision: Strict versioned strategy schema with builder-first compatibility
- **Rationale**: The constitution requires all strategies to be representable through a no-code builder and validated before any downstream workflow. A strict versioned schema supports import/export, AI generation, duplication, persistence, validation, and future migrations.
- **Alternatives considered**:
  - Freeform rule definitions: rejected because they reduce validation quality and builder compatibility.
  - Provider-specific strategy payloads: rejected because they undermine portability across markets and adapters.

## Decision: Candle-by-candle backtesting with shared risk enforcement
- **Rationale**: The constitution requires no lookahead bias, explicit fees/slippage/spread handling, order and signal tracking, and shared risk rules across simulation workflows. A candle-by-candle engine keeps backtest and paper trading behavior aligned.
- **Alternatives considered**:
  - Vectorized result-only simulation: rejected because it obscures order timing and risk enforcement.
  - Separate backtest and paper-trading logic stacks: rejected because they can drift in behavior.

## Decision: Optimization and walk-forward analysis layered on validated strategies
- **Rationale**: Parameter discovery, grid/random search, train/test splits, and walk-forward comparisons should operate on validated strategy definitions and reuse backtest mechanics to preserve result consistency.
- **Alternatives considered**:
  - Ad hoc optimizer-specific strategy representations: rejected because they create divergence from the builder and AI flows.
  - Optimization without out-of-sample comparison: rejected because the constitution requires overfitting warnings.

## Decision: AI assistant limited to advisory workflows behind schema validation
- **Rationale**: The constitution allows AI to generate, explain, improve, and debug strategies, but forbids direct bot control or trade execution. AI responses must therefore be schema-validated and surfaced with assumptions and warnings before user adoption.
- **Alternatives considered**:
  - AI with autonomous bot control: rejected because it violates explicit user control requirements.
  - AI output saved without validation: rejected because it violates constitution-mandated validation gates.

## Decision: Local background worker for scheduled paper trading evaluation
- **Rationale**: The MVP needs scheduled signal evaluation, bot lifecycle control, and local-only operation. A simple local worker process or thread-based scheduler is sufficient for one-user paper trading without introducing cloud orchestration.
- **Alternatives considered**:
  - External queue infrastructure: rejected because it adds operational overhead inconsistent with local-first MVP goals.
  - Running bot logic only inside request handlers: rejected because paper bots need lifecycle execution outside manual API calls.

## Decision: Risk disclaimers and logs treated as first-class product outputs
- **Rationale**: The constitution requires warnings on all risky surfaces and bot-decision logging. Design must therefore include reusable disclaimer components in the frontend and structured bot/audit logs in backend persistence.
- **Alternatives considered**:
  - Page-specific ad hoc warning text: rejected because consistency is mandatory.
  - Minimal logging limited to failures: rejected because every bot decision must be explainable.
