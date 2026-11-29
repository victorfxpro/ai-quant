---

description: "Task list for Personal AI Quant Trading MVP"
---

# Tasks: Personal AI Quant Trading MVP

**Input**: Design documents from `/specs/001-ai-quant-bot-builder/`

**Prerequisites**: [plan.md](./plan.md), [spec.md](./spec.md), [research.md](./research.md), [data-model.md](./data-model.md), [contracts/openapi.yaml](./contracts/openapi.yaml), [quickstart.md](./quickstart.md)

**Tests**: Tests are required by the specification for schema validation, indicators, providers, evaluation, risk, backtesting, AI validation, paper trading lifecycle, and API smoke coverage.

**Organization**: Tasks are grouped into the requested implementation phases while user-story delivery remains explicit through `[US1]` to `[US5]` labels.

## User Story Mapping

- **US1**: Create and validate a no-code trading strategy
- **US2**: Generate and refine strategies with AI assistance
- **US3**: Run trustworthy backtests and analysis
- **US4**: Run and supervise simulated paper trading bots
- **US5**: Configure providers and explore markets locally

## Independent Test Criteria by User Story

- **US1**: A user can create, validate, save, edit, duplicate, export, import, and delete a strategy locally without writing code.
- **US2**: A user can submit a natural-language strategy request, review warnings and explanations, save a valid generated strategy, and request variants or improvements.
- **US3**: A user can run single-asset and multi-asset backtests, review metrics and charts, and run optimization and walk-forward analysis with overfitting warnings.
- **US4**: A user can start, pause, resume, stop, and manually intervene in a paper bot while viewing logs, orders, positions, equity, and enforced risk checks.
- **US5**: A user can configure local providers, search symbols across market types, preview market data, and understand provider capability limits.

## Phase 1: Repository and development setup

- [x] T001 Create monorepo folders in `frontend/`, `backend/`, `docs/`, and `scripts/` with placeholder files where needed.
  - Depends on: None
  - Acceptance criteria: Top-level folders exist and match the structure in [plan.md](./plan.md).
- [x] T002 Initialize FastAPI backend scaffold in `backend/app/main.py`, `backend/app/config.py`, and `backend/pyproject.toml`.
  - Depends on: T001
  - Acceptance criteria: Backend package installs locally and `backend/app/main.py` exposes an app entrypoint.
- [x] T003 [P] Initialize Next.js App Router frontend scaffold in `frontend/package.json`, `frontend/tsconfig.json`, `frontend/next.config.ts`, and `frontend/app/page.tsx`.
  - Depends on: T001
  - Acceptance criteria: Frontend installs locally and renders a placeholder home page.
- [x] T004 [P] Add Tailwind CSS setup in `frontend/tailwind.config.ts`, `frontend/postcss.config.js`, and `frontend/app/globals.css`.
  - Depends on: T003
  - Acceptance criteria: Tailwind utility classes are available in the frontend app.
- [x] T005 Configure SQLite, SQLAlchemy, Alembic, and local environment loading in `backend/app/database.py`, `backend/alembic.ini`, `backend/alembic/env.py`, and `.env.example`.
  - Depends on: T002
  - Acceptance criteria: Backend can resolve a local SQLite URL from environment configuration and Alembic is wired.
- [x] T006 [P] Add repository-level docs and run scripts in `README.md`, `scripts/dev/run_backend.ps1`, `scripts/dev/run_frontend.ps1`, and `scripts/dev/run_all.ps1`.
  - Depends on: T001
  - Acceptance criteria: README describes local startup and scripts launch the intended app targets.
- [x] T007 Implement backend health endpoint in `backend/app/routes/health.py` and register it from `backend/app/main.py`.
  - Depends on: T002
  - Acceptance criteria: `GET /health` returns HTTP 200 with a basic health payload.
- [x] T008 [P] Create frontend shell layout in `frontend/app/layout.tsx`, `frontend/components/layout/AppShell.tsx`, and `frontend/components/layout/SidebarNav.tsx`.
  - Depends on: T003, T004
  - Acceptance criteria: Frontend pages render within a shared application shell and navigation placeholder.
- [x] T009 [P] Add initial backend and frontend test harness files in `backend/tests/conftest.py`, `backend/tests/smoke/test_health.py`, `frontend/tests/setup.ts`, and `frontend/tests/pages/home.test.tsx`.
  - Depends on: T002, T003
  - Acceptance criteria: Test runners discover baseline tests in both apps.
- [x] T010 Add backend health smoke validation and frontend shell smoke validation to local scripts in `scripts/dev/verify_backend.ps1` and `scripts/dev/verify_frontend.ps1`.
  - Depends on: T007, T008, T009
  - Acceptance criteria: Local verification scripts confirm health endpoint and app shell render.

## Phase 2: Database models

- [x] T011 Create core local configuration models in `backend/app/models/settings.py`, `backend/app/models/providers.py`, `backend/app/models/symbol_watchlist.py`, and `backend/app/models/market_data_cache.py`.
  - Depends on: T005
  - Acceptance criteria: Models match the allowed MVP tables and include no `user_id`, `tenant_id`, or auth-related fields.
- [x] T012 Create strategy persistence models in `backend/app/models/strategies.py` and `backend/app/models/strategy_versions.py`.
  - Depends on: T005
  - Acceptance criteria: Strategy models support version tracking and validation status without any user table dependency.
- [x] T013 Create backtesting persistence models in `backend/app/models/backtests.py`, `backend/app/models/backtest_trades.py`, `backend/app/models/backtest_orders.py`, and `backend/app/models/backtest_signals.py`.
  - Depends on: T005
  - Acceptance criteria: Backtest result tables support trade, order, and signal history persistence.
- [x] T014 Create optimization and walk-forward persistence models in `backend/app/models/optimization_runs.py`, `backend/app/models/optimization_results.py`, and `backend/app/models/walk_forward_runs.py`.
  - Depends on: T005
  - Acceptance criteria: Optimization and walk-forward entities support status, metric summaries, and warning storage.
- [x] T015 Create paper trading persistence models in `backend/app/models/paper_accounts.py`, `backend/app/models/paper_bots.py`, `backend/app/models/paper_orders.py`, `backend/app/models/paper_positions.py`, `backend/app/models/paper_trades.py`, and `backend/app/models/bot_logs.py`.
  - Depends on: T005
  - Acceptance criteria: Paper trading tables model lifecycle, PnL, orders, positions, trades, and bot logs without live-trading fields.
- [x] T016 Create `AIArtifact` persistence model in `backend/app/models/ai_artifacts.py` with `artifact_type`, `input_prompt`, `output_json`, `output_text`, `warnings`, `assumptions`, `validation_status`, and optional `strategy_id` support for local auditability.
  - Depends on: T005
  - Acceptance criteria: AI artifact persistence supports generated strategies, explanations, improvements, and variants without introducing user-scoped ownership fields.
- [x] T017 Generate initial Alembic migration in `backend/alembic/versions/` covering all MVP tables and explicitly excluding `users` or `user_id` columns.
  - Depends on: T011, T012, T013, T014, T015, T016
  - Acceptance criteria: Alembic upgrade creates the required tables and no forbidden auth or tenancy structures.

## Phase 3: Provider adapter architecture (US5)

**Goal**: Create a pluggable provider layer for symbol search, market metadata, OHLCV access, and capability reporting.

- [x] T018 [US5] Define the `MarketDataProvider` interface in `backend/app/providers/base.py` with `search_symbols`, `get_symbol_metadata`, `get_ohlcv`, `get_latest_price`, `get_supported_timeframes`, and `get_supported_markets`.
  - Depends on: T005
  - Acceptance criteria: All required interface methods are declared and documented for adapter implementations.
- [x] T019 [US5] Create provider registry and provider configuration schemas in `backend/app/providers/registry.py` and `backend/app/schemas/provider.py`.
  - Depends on: T018
  - Acceptance criteria: Registry resolves enabled adapters and schemas validate provider configuration payloads.
- [x] T020 [P] [US5] Implement deterministic `MockProvider` and tests in `backend/app/providers/mock_provider.py` and `backend/tests/unit/test_mock_provider.py`.
  - Depends on: T018, T019
  - Acceptance criteria: Mock provider returns repeatable symbols, metadata, OHLCV, and price data for tests.
- [x] T021 [US5] Implement `YFinanceProvider` in `backend/app/providers/yfinance_provider.py`.
  - Depends on: T018, T019
  - Acceptance criteria: Provider supports normalized symbol search, metadata lookup, OHLCV retrieval, and capability reporting for supported markets.
- [x] T022 [US5] Implement `CCXTProvider` in `backend/app/providers/ccxt_provider.py`.
  - Depends on: T018, T019
  - Acceptance criteria: Provider supports normalized crypto market discovery and OHLCV retrieval with exchange capability reporting.
- [x] T023 [US5] Implement a forex and supplementary market data adapter in `backend/app/providers/twelve_data_provider.py` or `backend/app/providers/alpha_vantage_provider.py`.
  - Depends on: T018, T019
  - Acceptance criteria: Adapter exposes supported markets, timeframes, and normalized symbol metadata for the selected provider.
- [x] T024 [US5] Implement a non-live placeholder premium adapter in `backend/app/providers/polygon_provider.py`.
  - Depends on: T018, T019
  - Acceptance criteria: Placeholder provider registers capabilities safely without enabling unsupported execution behavior.
- [x] T025 [US5] Add non-live future broker-compatible adapter capability contracts for stock/options extensibility in `backend/app/providers/broker_capabilities.py` and `backend/app/schemas/broker_adapter.py`.
  - Depends on: T018, T019
  - Acceptance criteria: Placeholder broker-compatible contracts exist for future integration planning and expose no live order-execution support in MVP.
- [x] T026 [US5] Add provider health checks and normalization service logic in `backend/app/services/provider_service.py`.
  - Depends on: T020, T021, T022, T023, T024, T025
  - Acceptance criteria: Service can report provider status, normalize results, and reject disabled providers.
- [x] T027 [US5] Add local market data cache service in `backend/app/services/market_data_cache.py`.
  - Depends on: T011, T026
  - Acceptance criteria: Cache service stores time-bounded provider responses for preview and analysis workflows.
- [x] T028 [US5] Add `/providers`, `/markets/search`, `/markets/metadata`, `/market-data/ohlcv`, and `/market-data/preview` routes in `backend/app/routes/providers.py`, `backend/app/routes/markets.py`, and `backend/app/routes/market_data.py`.
  - Depends on: T026, T027
  - Acceptance criteria: Contract routes return normalized provider and market data responses.

## Phase 4: Unified market and symbol model (US5)

**Goal**: Normalize supported market types, symbol metadata, timeframes, and capability display.

- [x] T029 [US5] Define market types, timeframe schema, and provider capabilities schema in `backend/app/schemas/market.py`.
  - Depends on: T019
  - Acceptance criteria: Schemas encode `stock`, `etf`, `crypto`, `forex`, `future`, `commodity`, `index`, and `option` plus timeframe and capability metadata.
- [x] T030 [US5] Implement symbol metadata normalization service in `backend/app/services/symbol_normalization.py` using the required fields `symbol`, `display_name`, `provider`, `market_type`, `exchange`, `currency`, `timezone`, `tradable`, `supports_intraday`, and `supports_shorting`.
  - Depends on: T026, T029
  - Acceptance criteria: Normalization output consistently maps provider-specific data into the unified symbol model.
- [x] T031 [P] [US5] Build reusable provider and market badges plus symbol search UI in `frontend/components/markets/ProviderBadge.tsx`, `frontend/components/markets/MarketTypeBadge.tsx`, and `frontend/components/markets/SymbolSearch.tsx`.
  - Depends on: T008, T029, T030
  - Acceptance criteria: UI components display normalized provider and market metadata and accept search results from the API client.
- [x] T032 [US5] Build the market browser page, capability display, and watchlist UI in `frontend/app/markets/page.tsx` and `frontend/components/markets/MarketBrowser.tsx`.
  - Depends on: T028, T031
  - Acceptance criteria: User can browse search results, preview metadata, understand unsupported combinations, and manage watchlist entries.

## Phase 5: Strategy JSON schema (US1) 🎯 MVP

**Goal**: Define a strict versioned strategy schema compatible with the no-code builder and all downstream workflows.

- [x] T033 [US1] Create versioned strategy schemas in `backend/app/schemas/strategy.py` for `StrategyDefinition`, `MarketUniverse`, `RuleGroup`, `Condition`, `IndicatorRef`, `NumberRef`, `PriceRef`, `RiskConfig`, `PortfolioConfig`, and `ExecutionConfig`.
  - Depends on: T029
  - Acceptance criteria: Strategy schema covers market universe, symbols, timeframe, provider, nested rule groups, indicators, operators, risk config, portfolio config, execution config, and metadata.
- [x] T034 [US1] Implement nested `AND`/`OR` validation plus unsupported provider/timeframe, indicator, and risk-setting checks in `backend/app/services/strategy_validator.py`.
  - Depends on: T033, T026
  - Acceptance criteria: Validation rejects unsupported combinations and explains failures before save or execution.
- [x] T035 [P] [US1] Add sample strategies in `backend/tests/fixtures/strategies/` and `docs/strategy-examples/`.
  - Depends on: T033
  - Acceptance criteria: Sample strategies cover valid and invalid examples across supported rule types.
- [x] T036 [US1] Add schema validation tests in `backend/tests/unit/test_strategy_schema.py`.
  - Depends on: T034, T035
  - Acceptance criteria: Tests cover required fields, nested logic, invalid indicators, invalid risk settings, and unsupported provider/timeframe combinations.

## Phase 6: Strategy CRUD API (US1)

**Goal**: Persist, version, validate, import, export, and duplicate local strategies.

- [x] T037 [US1] Implement strategy service and version service in `backend/app/services/strategy_service.py` and `backend/app/services/strategy_version_service.py`.
  - Depends on: T012, T033, T034
  - Acceptance criteria: Services can create, update, version, and validate strategies before persistence.
- [x] T038 [US1] Create strategy create, list, get, update, and delete endpoints in `backend/app/routes/strategies.py`.
  - Depends on: T037
  - Acceptance criteria: CRUD endpoints match the contract and enforce local-only validation rules.
- [x] T039 [US1] Create strategy duplicate, export, import, and validate endpoints in `backend/app/routes/strategies.py` and `backend/app/services/strategy_io.py`.
  - Depends on: T037, T038
  - Acceptance criteria: Duplicate/export/import preserve schema versioning and invalid payloads are rejected safely.
- [x] T040 [US1] Persist strategy versions and validation outcomes through `backend/app/models/strategy_versions.py` and `backend/app/services/strategy_version_service.py`.
  - Depends on: T037, T039
  - Acceptance criteria: Every update writes a retrievable version record with validation status and assumptions.
- [x] T041 [US1] Persist AI artifacts for generated strategies, explanations, improvements, and variants in `backend/app/services/ai_artifact_service.py` and `backend/app/models/ai_artifacts.py`.
  - Depends on: T016, T037
  - Acceptance criteria: AI-generated outputs are stored locally with warnings, assumptions, validation status, and optional strategy linkage.
- [x] T042 [US1] Add API tests for strategy endpoints in `backend/tests/integration/test_strategy_routes.py`.
  - Depends on: T038, T039, T040
  - Acceptance criteria: Tests cover create, list, get, update, delete, duplicate, export, import, and validate flows.

## Phase 7: Indicator engine (US3)

**Goal**: Provide deterministic indicator calculation services for strategy evaluation and analysis.

- [x] T040 [US3] Implement OHLCV, SMA, EMA, WMA, RSI, MACD, and Momentum calculations in `backend/app/engine/indicators/core.py` and `backend/app/engine/indicators/momentum.py`.
  - Depends on: T031
  - Acceptance criteria: Indicator service returns deterministic outputs for core trend and momentum inputs.
- [x] T041 [US3] Implement Bollinger Bands, ATR, ADX, Stochastic, VWAP, OBV, ROC, and Percent Change calculations in `backend/app/engine/indicators/volatility.py`, `backend/app/engine/indicators/volume.py`, and `backend/app/engine/indicators/price.py`.
  - Depends on: T040
  - Acceptance criteria: Requested volatility and volume indicators are available with provider-aware input handling.
- [x] T042 [US3] Implement Donchian Channels, Keltner Channels, Supertrend, Rolling Volatility, Rolling High, Rolling Low, and Z-score calculations in `backend/app/engine/indicators/channels.py` and `backend/app/engine/indicators/statistics.py`.
  - Depends on: T041
  - Acceptance criteria: Advanced indicator modules produce deterministic outputs for strategy evaluation.
- [x] T043 [US3] Add deterministic indicator tests in `backend/tests/unit/test_indicators_core.py`, `backend/tests/unit/test_indicators_volume.py`, and `backend/tests/unit/test_indicators_channels.py`.
  - Depends on: T040, T041, T042
  - Acceptance criteria: Every requested indicator has test coverage using fixed sample data.

## Phase 8: Strategy evaluation engine (US3)

**Goal**: Resolve expressions, evaluate rule groups, and generate signals without lookahead bias.

- [x] T044 [US3] Implement expression and reference resolution in `backend/app/engine/expression_resolver.py`.
  - Depends on: T031, T040, T041, T042
  - Acceptance criteria: Resolver can map numeric, price, and indicator references to candle-scoped values.
- [x] T045 [US3] Implement condition evaluation for greater than, less than, greater than or equal, less than or equal, equal, not equal, between, outside range, rising, falling, percent change above, and percent change below in `backend/app/engine/condition_evaluator.py`.
  - Depends on: T044
  - Acceptance criteria: Condition evaluator returns correct boolean outcomes for all supported comparison types.
- [x] T046 [US3] Implement `crosses_above`, `crosses_below`, and nested rule-group evaluation in `backend/app/engine/rule_group_evaluator.py`.
  - Depends on: T045
  - Acceptance criteria: Nested `AND`/`OR` groups and cross conditions evaluate correctly over sequential candles.
- [x] T047 [US3] Implement signal generation with no-lookahead safeguards in `backend/app/engine/signal_engine.py`.
  - Depends on: T046
  - Acceptance criteria: Signal generation only uses current and prior candle information and emits auditable signal records.
- [x] T048 [US3] Add evaluation tests in `backend/tests/unit/test_signal_engine.py`.
  - Depends on: T045, T046, T047
  - Acceptance criteria: Tests cover expression resolution, nested groups, cross logic, and no-lookahead behavior.

## Phase 9: Risk engine (US3, US4)

**Goal**: Enforce shared sizing and risk controls before any simulated order is created.

- [x] T049 [US3] Implement percent-of-equity, fixed-cash, fixed-quantity, and volatility-based sizing in `backend/app/risk/sizing.py`.
  - Depends on: T044
  - Acceptance criteria: Risk sizing returns deterministic order size proposals for all supported modes.
- [x] T050 [US3] Implement max position size, max asset exposure, max market exposure, and max open positions checks in `backend/app/risk/limits.py`.
  - Depends on: T049
  - Acceptance criteria: Limit checks block orders that violate exposure or concurrency rules.
- [x] T051 [US3] Implement max daily loss, max drawdown kill switch, stop loss, take profit, trailing stop, and trade cooldown logic in `backend/app/risk/rules.py`.
  - Depends on: T049, T050
  - Acceptance criteria: Rule engine can reject, close, or prevent simulated positions according to configured limits.
- [x] T052 [US3] Add risk engine orchestration and tests in `backend/app/risk/engine.py` and `backend/tests/unit/test_risk_engine.py`.
  - Depends on: T050, T051
  - Acceptance criteria: Shared risk engine runs before simulated order creation and test coverage verifies required controls.

## Phase 10: Backtesting engine (US3)

**Goal**: Run candle-by-candle backtests with robust simulation state and persistence.

- [x] T053 [US3] Create backtest request and response schemas in `backend/app/schemas/backtest.py`.
  - Depends on: T031, T052
  - Acceptance criteria: Schemas cover single-asset, multi-asset, and portfolio backtest inputs and result references.
- [x] T054 [US3] Implement backtest data loading and indicator pipeline in `backend/app/backtesting/data_loader.py` and `backend/app/backtesting/pipeline.py`.
  - Depends on: T025, T043, T053
  - Acceptance criteria: Backtests can load normalized market data and compute indicators before simulation begins.
- [x] T055 [US3] Implement candle-by-candle order simulation for market, limit, and stop orders in `backend/app/backtesting/simulator.py`.
  - Depends on: T047, T052, T054
  - Acceptance criteria: Simulator processes candles sequentially and applies correct order-type behavior.
- [x] T056 [US3] Implement portfolio state tracking for cash, positions, equity, orders, trades, and signals in `backend/app/backtesting/state.py`.
  - Depends on: T055
  - Acceptance criteria: State tracker records all required backtest artifacts and supports long-only and short simulation modes.
- [x] T057 [US3] Persist backtest runs and expose `/backtests/run`, `/backtests`, and `/backtests/{id}` in `backend/app/services/backtest_service.py` and `backend/app/routes/backtests.py`.
  - Depends on: T013, T053, T056
  - Acceptance criteria: Backtest API matches the contract and stores results locally for later retrieval.
- [x] T058 [US3] Add backtesting tests in `backend/tests/integration/test_backtesting_engine.py`.
  - Depends on: T055, T056, T057
  - Acceptance criteria: Tests cover no-lookahead, fees, slippage, spread, multi-asset, portfolio, and persistence behavior.

## Phase 11: Backtesting metrics and reports (US3)

**Goal**: Calculate required performance metrics and persist rich report outputs.

- [x] T059 [US3] Implement total return, annualized return, max drawdown, Sharpe ratio, Sortino ratio, Calmar ratio, win rate, loss rate, profit factor, average trade, average win, average loss, largest win, largest loss, number of trades, exposure time, volatility, fees paid, and slippage estimate in `backend/app/backtesting/metrics.py`.
  - Depends on: T056
  - Acceptance criteria: Metrics module returns all requested values from stored backtest state.
- [x] T060 [US3] Implement equity curve, drawdown curve, monthly returns table, and benchmark/buy-and-hold comparison builders in `backend/app/backtesting/reports.py`.
  - Depends on: T059
  - Acceptance criteria: Report builder outputs the required visual and tabular datasets for the UI.
- [x] T061 [US3] Extend backtest persistence and detail APIs for report outputs in `backend/app/services/backtest_service.py` and `backend/app/routes/backtests.py`.
  - Depends on: T057, T060
  - Acceptance criteria: Backtest detail responses include metrics, curves, warnings, and report references.
- [x] T062 [US3] Add metrics and report tests in `backend/tests/unit/test_backtest_metrics.py`.
  - Depends on: T059, T060, T061
  - Acceptance criteria: Tests verify metrics and report datasets for deterministic sample backtests.

## Phase 12: Optimization engine (US3)

**Goal**: Detect tunable strategy parameters and rank optimization candidates safely.

- [x] T063 [US3] Implement parameter discovery and range schemas in `backend/app/optimization/parameter_space.py` and `backend/app/schemas/optimization.py`.
  - Depends on: T031, T057
  - Acceptance criteria: Optimizer can infer tunable parameters from valid strategy JSON.
- [x] T064 [US3] Implement grid search and random search runners in `backend/app/optimization/search.py`.
  - Depends on: T063, T057, T059
  - Acceptance criteria: Search runners evaluate candidate parameter sets and return ranked metric outputs.
- [x] T065 [US3] Persist optimization runs and expose `/optimization/run`, `/optimization`, and `/optimization/{id}` in `backend/app/services/optimization_service.py` and `backend/app/routes/optimization.py`.
  - Depends on: T014, T064
  - Acceptance criteria: Optimization API stores run metadata, candidate results, and selected ranking metrics.
- [x] T066 [US3] Add optimization tests in `backend/tests/integration/test_optimization.py`.
  - Depends on: T064, T065
  - Acceptance criteria: Tests cover parameter detection, grid/random search, result ranking, and persistence.

## Phase 13: Walk-forward analysis (US3)

**Goal**: Compare train/test performance across rolling windows and surface overfitting warnings.

- [x] T067 [US3] Implement walk-forward request schema and rolling train/test window splitting in `backend/app/schemas/walk_forward.py` and `backend/app/optimization/walk_forward.py`.
  - Depends on: T063, T064
  - Acceptance criteria: Walk-forward requests define rolling windows and reuse validated strategy inputs.
- [x] T068 [US3] Implement train/test optimization evaluation and overfitting warnings in `backend/app/optimization/walk_forward.py` and `backend/app/optimization/overfitting.py`.
  - Depends on: T067
  - Acceptance criteria: Walk-forward analysis returns out-of-sample comparisons and explicit overfitting warnings.
- [x] T069 [US3] Persist walk-forward runs and expose `/walk-forward/run`, `/walk-forward`, and `/walk-forward/{id}` in `backend/app/services/walk_forward_service.py` and `backend/app/routes/walk_forward.py`.
  - Depends on: T014, T068
  - Acceptance criteria: Walk-forward API stores run history and returns result summaries matching the contract.
- [x] T070 [US3] Add walk-forward tests in `backend/tests/integration/test_walk_forward.py`.
  - Depends on: T067, T068, T069
  - Acceptance criteria: Tests cover rolling windows, out-of-sample aggregation, persistence, and warnings.

## Phase 14: AI strategy assistant (US2)

**Goal**: Generate, explain, improve, and variant strategies through advisory-only AI workflows.

- [x] T074 [US2] Add AI provider configuration and prompt templates in `backend/app/ai/config.py` and `backend/app/ai/prompts.py` using an OpenAI-compatible client surface with OpenRouter configured as the MVP provider implementation.
  - Depends on: T005, T033
  - Acceptance criteria: Prompt templates and config support local AI provider settings without exposing secrets in source control and preserve constitution-aligned terminology.
- [x] T075 [US2] Implement AI strategy service with strict JSON generation, explanation, improvement, variant generation, warnings, assumptions, schema validation, and AI artifact persistence in `backend/app/ai/service.py`, `backend/app/services/ai_strategy_service.py`, and `backend/app/services/ai_artifact_service.py`.
  - Depends on: T034, T041, T074
  - Acceptance criteria: AI outputs are validated against the strategy schema, persisted locally for auditability, and invalid JSON is handled safely.
- [x] T076 [US2] Add `/ai/generate-strategy`, `/ai/explain-strategy`, `/ai/improve-strategy`, and `/ai/generate-variants` routes plus safety restrictions in `backend/app/routes/ai.py`.
  - Depends on: T075
  - Acceptance criteria: AI routes match the contract and cannot start, stop, or modify paper bots autonomously.
- [x] T077 [US2] Add mocked AI tests in `backend/tests/integration/test_ai_routes.py`.
  - Depends on: T075, T076
  - Acceptance criteria: Tests cover valid AI output, invalid AI JSON, warning propagation, persistence of AI artifacts, and safety restrictions.

## Phase 15: Paper trading simulator (US4)

**Goal**: Run scheduled paper bots locally with shared risk checks and full decision logging.

- [x] T078 [US4] Implement paper account service, default paper account seed, bot lifecycle states, and bot state transitions in `backend/app/paper_trading/accounts.py`, `backend/app/paper_trading/bots.py`, and `scripts/seed/paper_account.py`.
  - Depends on: T015, T052
  - Acceptance criteria: Paper accounts and bots support `stopped`, `running`, `paused`, and `error` states with explicit user actions.
- [x] T079 [US4] Implement scheduled evaluation loop and simulated fill processing in `backend/app/paper_trading/worker.py` and `backend/scripts/worker/paper_worker.py`.
  - Depends on: T047, T055, T078
  - Acceptance criteria: Local worker evaluates running bots on schedule and simulates fills without live execution.
- [x] T080 [US4] Implement cash, equity, realized PnL, unrealized PnL, manual close, risk enforcement, and derived portfolio-state aggregation in `backend/app/paper_trading/execution.py` and `backend/app/services/portfolio_service.py`.
  - Depends on: T052, T079
  - Acceptance criteria: Paper execution updates account state correctly, blocks orders that fail risk checks, and exposes a derived portfolio-state service for local portfolio views.
- [x] T081 [US4] Expose `/paper-accounts`, `/paper-bots`, `/paper-bots/{id}`, `/paper-bots/{id}/start`, `/paper-bots/{id}/pause`, `/paper-bots/{id}/resume`, `/paper-bots/{id}/stop`, `/paper-orders`, `/paper-positions`, `/portfolio`, and `/bot-logs` in `backend/app/routes/paper_accounts.py`, `backend/app/routes/paper_bots.py`, `backend/app/routes/paper_orders.py`, `backend/app/routes/paper_positions.py`, `backend/app/routes/portfolio.py`, and `backend/app/routes/bot_logs.py`.
  - Depends on: T078, T079, T080
  - Acceptance criteria: Paper trading and portfolio-state APIs match the contract and log every bot decision.
- [x] T082 [US4] Add paper trading lifecycle and portfolio-state tests in `backend/tests/integration/test_paper_trading.py` and `backend/tests/integration/test_portfolio_route.py`.
  - Depends on: T079, T080, T081
  - Acceptance criteria: Tests cover bot lifecycle transitions, scheduled evaluation, manual close, risk blocks, log creation, and derived portfolio-state responses.

## Phase 16: Frontend foundation

- [x] T083 Create shared App Router structure and top status bar in `frontend/app/`, `frontend/components/layout/AppShell.tsx`, and `frontend/components/layout/TopStatusBar.tsx`.
  - Depends on: T008
  - Acceptance criteria: All planned routes can render within the shared shell and top status area.
- [x] T084 Create API client, loading/error/empty states, settings state management, and local environment config in `frontend/lib/api/client.ts`, `frontend/components/common/LoadingState.tsx`, `frontend/components/common/ErrorState.tsx`, `frontend/components/common/EmptyState.tsx`, and `frontend/lib/state/settings.ts`.
  - Depends on: T003, T007, T028
  - Acceptance criteria: Frontend can call backend routes and reuse consistent loading and error patterns.
- [x] T085 Create reusable `RiskDisclaimer` component in `frontend/components/disclaimers/RiskDisclaimer.tsx` and wire base usage in `frontend/app/layout.tsx`.
  - Depends on: T083
  - Acceptance criteria: Risk disclaimer component is reusable across AI, analysis, and paper trading flows.

## Phase 17: Market and provider frontend (US5)

**Goal**: Let the user configure local providers, search symbols, preview data, and manage watchlist workflows.

- [x] T086 [US5] Build provider settings page and local provider forms in `frontend/app/settings/providers/page.tsx` and `frontend/components/markets/ProviderSettingsForm.tsx`.
  - Depends on: T028, T084, T085
  - Acceptance criteria: User can save local provider settings and see capability or health information.
- [x] T087 [US5] Build markets page, market data preview, provider capability display, and watchlist UI in `frontend/app/markets/page.tsx` and `frontend/components/markets/`.
  - Depends on: T031, T032, T086
  - Acceptance criteria: User can search symbols, preview market data, view provider capabilities, and manage watchlist entries.
- [x] T088 [US5] Add frontend smoke tests for provider and market flows in `frontend/tests/pages/markets.test.js` and `frontend/tests/pages/providers.test.js`.
  - Depends on: T086, T087
  - Acceptance criteria: Tests verify local provider configuration and symbol search flows render and handle API states.

## Phase 18: Strategy frontend (US1) 🎯 MVP

**Goal**: Deliver the no-code strategy builder and local strategy management UI.

- [x] T089 [US1] Build strategy list, new strategy, and strategy detail pages in `frontend/app/strategies/page.tsx`, `frontend/app/strategies/new/page.tsx`, and `frontend/app/strategies/[id]/page.tsx`.
  - Depends on: T038, T039, T083, T084
  - Acceptance criteria: User can navigate strategy list, creation, and detail flows through the frontend.
- [x] T090 [US1] Build `StrategyBuilder`, `RuleGroupBuilder`, `ConditionBuilder`, `IndicatorSelector`, `RiskConfigForm`, `PortfolioConfigForm`, `ExecutionConfigForm`, and `StrategyJsonViewer` in `frontend/components/strategy-builder/`.
  - Depends on: T033, T034, T089
  - Acceptance criteria: Builder supports the schema-required fields and nested rule-group editing without requiring code entry.
- [x] T091 [US1] Add strategy duplicate/import/export UI and validation error display in `frontend/components/strategy-builder/StrategyActions.tsx` and `frontend/components/strategy-builder/ValidationErrors.tsx`.
  - Depends on: T039, T090
  - Acceptance criteria: User can duplicate, import, export, and review validation errors for strategy payloads.
- [x] T092 [US1] Add frontend tests for strategy workflows in `frontend/tests/pages/strategies.test.js`.
  - Depends on: T089, T090, T091
  - Acceptance criteria: Tests verify strategy CRUD, validation errors, and import/export action handling.

## Phase 19: AI builder frontend (US2)

**Goal**: Let the user generate and refine strategies with AI while reviewing warnings and explanations.

- [x] T093 [US2] Build AI strategy builder page and `AIChatBuilder` component in `frontend/app/ai-builder/page.tsx` and `frontend/components/ai-builder/AIChatBuilder.tsx`.
  - Depends on: T076, T083, T084, T085
  - Acceptance criteria: User can open an AI builder experience inside the shared shell.
- [x] T094 [US2] Add prompt input, generated strategy preview, explanation panel, warnings panel, save-generated-strategy action, variants UI, and improve-strategy UI in `frontend/components/ai-builder/`.
  - Depends on: T093
  - Acceptance criteria: AI outputs are reviewable, disclaimers are visible, user confirmation is required before saving, and persisted AI artifacts can be surfaced for later review.
- [x] T095 [US2] Add frontend tests for AI builder flows in `frontend/tests/pages/ai-builder.test.js`.
  - Depends on: T093, T094
  - Acceptance criteria: Tests verify prompt submission, AI response rendering, warnings display, save gating, and artifact review states.

## Phase 20: Backtesting frontend (US3)

**Goal**: Let the user run backtests and inspect metrics, charts, orders, trades, and signals.

- [x] T096 [US3] Build backtest list, runner, and result pages plus `BacktestRunForm` in `frontend/app/backtests/page.tsx`, `frontend/app/backtests/new/page.tsx`, and `frontend/app/backtests/[id]/page.tsx`, and `frontend/components/backtests/BacktestRunForm.tsx`.
  - Depends on: T057, T084, T085
  - Acceptance criteria: User can start and revisit backtest runs from the frontend.
- [x] T097 [US3] Build `MetricsCards`, `EquityCurveChart`, `DrawdownChart`, `MonthlyReturnsTable`, `TradeTable`, `OrdersTable`, `SignalTable`, and benchmark comparison view in `frontend/components/backtests/`.
  - Depends on: T060, T061, T096
  - Acceptance criteria: Frontend renders the required performance metrics and report datasets.
- [x] T098 [US3] Add backtesting page tests and disclaimer coverage in `frontend/tests/pages/backtests.test.js`.
  - Depends on: T096, T097
  - Acceptance criteria: Tests verify run form rendering, result views, and risk disclaimer visibility.

## Phase 21: Optimization frontend (US3)

**Goal**: Surface parameter search workflows and ranked optimization results.

- [x] T099 [US3] Build optimization page, run form, parameter range editor, results table, and detail view in `frontend/app/optimization/page.tsx`, `frontend/app/optimization/[id]/page.tsx`, and `frontend/components/optimization/`.
  - Depends on: T065, T084, T085
  - Acceptance criteria: User can start optimization runs, edit ranges, and inspect ranked results.
- [x] T100 [US3] Add overfitting warning display and optimization tests in `frontend/components/optimization/OverfittingWarning.tsx` and `frontend/tests/pages/optimization.test.js`.
  - Depends on: T099
  - Acceptance criteria: Frontend surfaces warnings and tests verify result and warning rendering.

## Phase 22: Walk-forward frontend (US3)

**Goal**: Surface walk-forward workflows with train/test segment reporting and out-of-sample comparisons.

- [x] T101 [US3] Build walk-forward page, run form, results view, train/test segment chart, and out-of-sample metrics display in `frontend/app/walk-forward/page.tsx`, `frontend/app/walk-forward/[id]/page.tsx`, and `frontend/components/walk-forward/`.
  - Depends on: T069, T084, T085
  - Acceptance criteria: User can start walk-forward runs and review segmented results.
- [x] T102 [US3] Add overfitting warning display and walk-forward tests in `frontend/components/walk-forward/OverfittingWarning.tsx` and `frontend/tests/pages/walk-forward.test.js`.
  - Depends on: T101
  - Acceptance criteria: Frontend displays overfitting warnings and tests verify key result states.

## Phase 23: Paper trading frontend (US4)

**Goal**: Let the user supervise paper bots, orders, positions, logs, and risk state.

- [x] T103 [US4] Build paper trading dashboard, bot list, bot detail, `PaperBotControls`, paper account summary, positions page, orders page, logs page, manual close action, bot status badges, and risk-limit display in `frontend/app/paper-trading/page.tsx`, `frontend/app/paper-trading/bots/[id]/page.tsx`, `frontend/app/orders/page.tsx`, `frontend/app/positions/page.tsx`, and `frontend/components/paper-trading/`.
  - Depends on: T081, T084, T085
  - Acceptance criteria: User can view and control paper bots, inspect orders and positions, and see risk and status information.
- [x] T104 [US4] Add paper trading frontend tests in `frontend/tests/pages/paper-trading.test.js`, `frontend/tests/pages/orders.test.js`, and `frontend/tests/pages/positions.test.js`.
  - Depends on: T103
  - Acceptance criteria: Tests verify bot control surfaces, orders and positions views, and API state handling.

## Phase 24: Dashboard and portfolio frontend

- [x] T105 Build dashboard page with provider status, saved strategies, recent backtests, active paper bots, paper portfolio equity, recent logs, and safety disclaimer in `frontend/app/page.tsx` and `frontend/components/dashboard/`.
  - Depends on: T087, T092, T098, T104
  - Acceptance criteria: Dashboard summarizes the core MVP workflows and always shows a safety disclaimer.
- [x] T106 Build portfolio page with allocation by asset, allocation by market, and simulated PnL views in `frontend/app/portfolio/page.tsx` and `frontend/components/portfolio/`.
  - Depends on: T081, T103
  - Acceptance criteria: Portfolio page presents simulated holdings and allocation breakdowns from the derived portfolio-state API and paper trading state.
- [x] T107 Add dashboard and portfolio tests in `frontend/tests/pages/dashboard.test.js` and `frontend/tests/pages/portfolio.test.js`.
  - Depends on: T105, T106
  - Acceptance criteria: Tests verify dashboard summaries, disclaimer visibility, and portfolio render states.

## Phase 25: Testing and quality

- [x] T108 Add backend API smoke tests and sample data fixtures in `backend/tests/smoke/test_api_smoke.py` and `backend/tests/fixtures/`.
  - Depends on: T028, T042, T057, T065, T069, T076, T081
  - Acceptance criteria: Smoke suite exercises the major contract routes with local fixtures, including the portfolio-state endpoint.
- [x] T109 Add end-to-end local MVP checklist and browser smoke flow in `frontend/tests/e2e/mvp.spec.ts` and `specs/001-ai-quant-bot-builder/checklists/mvp-e2e.md`.
  - Depends on: T088, T092, T095, T098, T100, T102, T104, T107
  - Acceptance criteria: Checklist and E2E script cover the quickstart MVP workflow from provider setup through paper trading and portfolio review.
- [x] T110 Add linting, formatting, and type-checking configuration in `backend/pyproject.toml`, `frontend/eslint.config.mjs`, `frontend/prettier.config.mjs`, and `.editorconfig`.
  - Depends on: T002, T003
  - Acceptance criteria: Repository exposes repeatable lint, format, and type-check commands for both apps.
- [x] T111 Fix API error states and shared empty/loading handling in `backend/app/utils/errors.py` and `frontend/components/common/`.
  - Depends on: T084, T108, T109, T110
  - Acceptance criteria: Common error payloads and frontend error views handle expected failure cases consistently.

## Phase 26: Documentation and final polish

- [x] T112 Update `README.md`, `docs/setup.md`, and `docs/providers.md` with setup instructions, environment variables, provider API key guidance, and OpenAI-compatible AI provider wording that names OpenRouter as the MVP implementation.
  - Depends on: T006, T086, T110
  - Acceptance criteria: Documentation explains local install, run, provider configuration, and AI provider setup with consistent terminology.
- [x] T113 Add strategy JSON, backtesting limitations, paper trading limitations, portfolio-state API notes, and safety disclaimer docs in `docs/strategy-schema.md`, `docs/backtesting.md`, `docs/paper-trading.md`, `docs/portfolio.md`, and `docs/safety.md`.
  - Depends on: T034, T061, T081, T085
  - Acceptance criteria: Docs describe schema rules, simulation limits, portfolio-state behavior, and warnings consistent with the constitution.
- [x] T114 Add MVP demo workflow, troubleshooting guide, screenshot placeholders, and confirm local end-to-end run in `docs/demo-workflow.md`, `docs/troubleshooting.md`, and `docs/screenshots/.gitkeep`.
  - Depends on: T109, T112, T113
  - Acceptance criteria: Documentation supports a full local MVP walkthrough and notes troubleshooting steps for core flows.

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1** must complete before any database, provider, or frontend feature work.
- **Phase 2** blocks all backend feature domains that require persistence.
- **Phase 3** and **Phase 4** establish provider and market foundations used by US1, US3, and US5.
- **Phase 5** and **Phase 6** form the MVP-first backbone for US1.
- **Phase 7** through **Phase 13** deliver the technical backbone for US3.
- **Phase 14** depends on the strategy schema and validation stack from US1.
- **Phase 15** depends on risk, evaluation, and persistence infrastructure from earlier phases.
- **Phase 16** prepares shared frontend infrastructure used by all later frontend phases.
- **Phase 17** to **Phase 23** can be implemented in priority order with overlap once their backend APIs exist.
- **Phase 24** depends on multiple completed feature domains for dashboard summaries.
- **Phase 25** and **Phase 26** finalize quality and documentation across all stories.

### User Story Dependencies

- **US1 (MVP first)**: Depends on Phases 1–5; can be validated independently after Phase 18.
- **US5**: Depends on Phases 1–4 and Phase 17; can be validated independently before AI or paper trading work.
- **US2**: Depends on US1 schema/validation readiness and Phase 19 frontend work.
- **US3**: Depends on provider, strategy, indicator, evaluation, and risk foundations plus Phases 20–22.
- **US4**: Depends on US1, US3, and Phase 23 frontend controls.

## Parallel Opportunities

- `T003`, `T004`, `T006`, `T008`, and `T009` can run in parallel after repository scaffolding starts.
- `T020`, `T021`, `T022`, `T023`, and `T024` can progress in parallel once the provider interface and registry exist.
- `T035` can run in parallel with validator implementation after the base strategy schema exists.
- Frontend test tasks (`T088`, `T092`, `T095`, `T098`, `T100`, `T102`, `T104`, `T107`) can run in parallel after their related UI phases are implemented.
- Documentation tasks `T112` and `T113` can begin in parallel once their source features are complete.

## Parallel Example: US1

```text
- T035 [P] [US1] Add sample strategies in backend/tests/fixtures/strategies/ and docs/strategy-examples/
- T090 [US1] Build StrategyBuilder, RuleGroupBuilder, ConditionBuilder, IndicatorSelector, RiskConfigForm, PortfolioConfigForm, ExecutionConfigForm, and StrategyJsonViewer in frontend/components/strategy-builder/
- T092 [US1] Add frontend tests for strategy workflows in frontend/tests/pages/strategies.test.tsx
```

## Implementation Strategy

### MVP First

1. Complete Phases 1–6 and 18 to deliver **US1**.
2. Validate the US1 independent test criteria before expanding scope.
3. Add Phase 17 if provider UX is needed for end-user validation during MVP review.

### Incremental Delivery

1. Deliver **US1** (strategy creation and validation).
2. Deliver **US5** (provider setup and market exploration).
3. Deliver **US2** (AI-assisted strategy generation).
4. Deliver **US3** (backtesting, optimization, and walk-forward analysis).
5. Deliver **US4** (paper trading simulation).
6. Finish cross-cutting dashboard, quality, and documentation phases.

## Phase 27: Convergence

- [ ] T115 Wire provider settings UI to backend `/providers` APIs in `frontend/components/markets/ProviderSettingsForm.tsx`, `frontend/app/settings/providers/page.tsx`, and `frontend/lib/api/client.ts` per FR-005 and US5/AC1 (partial)
- [ ] T116 Wire market browser and symbol search to `/markets/search` and `/market-data/preview` in `frontend/components/markets/MarketBrowser.tsx`, `frontend/components/markets/SymbolSearch.tsx`, and `frontend/app/markets/page.tsx` per FR-006 and US5/AC2 (partial)
- [x] T117 Wire strategy frontend CRUD, validation, import, export, and duplicate flows to `/strategies` APIs in `frontend/app/strategies/page.tsx`, `frontend/app/strategies/new/page.tsx`, `frontend/app/strategies/[id]/page.tsx`, and `frontend/components/strategy-builder/` per FR-011 and US1 independent test (partial)
- [x] T118 Wire AI builder frontend to `/ai/generate-strategy`, `/ai/explain-strategy`, `/ai/improve-strategy`, and `/ai/generate-variants` in `frontend/app/ai-builder/page.tsx` and `frontend/components/ai-builder/AIChatBuilder.tsx` per FR-013, FR-014, and US2 independent test (partial)
- [x] T119 Wire backtesting frontend run/list/detail flows to `/backtests` APIs in `frontend/app/backtests/page.tsx`, `frontend/app/backtests/new/page.tsx`, `frontend/app/backtests/[id]/page.tsx`, and `frontend/components/backtests/` per FR-020 and US3/AC1 (partial)
- [x] T120 Wire optimization frontend to `/optimization` APIs in `frontend/app/optimization/page.tsx`, `frontend/app/optimization/[id]/page.tsx`, and `frontend/components/optimization/` per FR-022 and US3/AC2 (partial)
- [x] T121 Wire walk-forward frontend to `/walk-forward` APIs in `frontend/app/walk-forward/page.tsx`, `frontend/app/walk-forward/[id]/page.tsx`, and `frontend/components/walk-forward/` per FR-022 and US3/AC2 (partial)
- [x] T122 Wire paper-trading, orders, positions, logs, and portfolio frontend views to `/paper-accounts`, `/paper-bots`, `/paper-orders`, `/paper-positions`, `/portfolio`, and `/bot-logs` APIs in `frontend/app/paper-trading/`, `frontend/app/orders/page.tsx`, `frontend/app/positions/page.tsx`, `frontend/app/logs/page.tsx`, and `frontend/app/portfolio/page.tsx` per FR-023, FR-024, FR-027, and US4 independent test (partial)
- [x] T123 Persist backtest orders, trades, and signals to `backend/app/models/backtest_orders.py`, `backend/app/models/backtest_trades.py`, `backend/app/models/backtest_signals.py`, and `backend/app/services/backtest_service.py` per FR-018, FR-020, and T055–T061 (partial)
- [ ] T124 Implement distinct limit/stop execution semantics and fuller fee/slippage/spread handling in `backend/app/backtesting/simulator.py` and related backtesting modules per FR-018 and FR-020 (partial)
- [ ] T125 Replace synthetic optimization and walk-forward scoring with real backtest-backed candidate evaluation in `backend/app/optimization/search.py`, `backend/app/optimization/walk_forward.py`, and related services per T064 and T068 (partial)
- [ ] T126 Connect paper-trading worker evaluation to strategy signal generation, simulated order placement, and richer bot lifecycle logging in `backend/app/paper_trading/worker.py`, `backend/app/paper_trading/execution.py`, and `backend/app/routes/bot_logs.py` per FR-023 and FR-024 (partial)
- [ ] T127 Standardize shared backend API error handling and adopt reusable frontend loading/error/empty states in `backend/app/utils/errors.py`, backend route modules, and `frontend/components/common/` per T111 (partial)
