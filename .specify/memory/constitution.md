<!--
Sync Impact Report
Version change: template-unratified -> 1.0.0
Modified principles:
- [PRINCIPLE_1_NAME] -> I. Local-First Single-User MVP
- [PRINCIPLE_2_NAME] -> II. No Authentication or Multi-Tenancy in MVP
- [PRINCIPLE_3_NAME] -> III. Simulation-Only Trading Safety
- [PRINCIPLE_4_NAME] -> IV. AI Is Advisory Only
- [PRINCIPLE_5_NAME] -> V. Provider-Adapter and Unified Market Architecture
- Added principle: VI. Versioned No-Code Strategy Schema
- Added principle: VII. Backtesting and Optimization Integrity
- Added principle: VIII. Risk Engine Enforcement
- Added principle: IX. Local Persistence and Secret Safety
- Added principle: X. Testability, Usability, and Stack Consistency
Added sections:
- Product and Architecture Constraints
- Development Workflow and Quality Gates
Removed sections:
- None
Follow-up TODOs:
- None
-->
# Personal AI Quant Bot Builder Constitution

## Core Principles

### I. Local-First Single-User MVP
The MVP MUST target one local personal user and MUST run locally without requiring
cloud accounts, hosted dependencies for core operation, login, signup,
authentication, teams, organizations, subscriptions, payments, or user
management. All specifications, plans, tasks, and implementation decisions MUST
optimize for a local-first workflow before considering future hosted expansion.
Rationale: constraining the MVP to one local user keeps architecture, security,
and operations aligned with the intended product stage.

### II. No Authentication or Multi-Tenancy in MVP
The MVP MUST exclude authentication and multi-tenant design from all schemas,
models, routes, services, and UI flows. The system MUST NOT create or depend on
users, profiles, accounts, sessions, roles, permissions, subscriptions,
user_id, tenant_id, or organization_id structures. If future authentication,
accounts, or payments are mentioned, they MUST be explicitly recorded as out of
scope for the MVP rather than silently introduced. Rationale: banning auth and
multi-tenancy prevents accidental platform expansion that would distort MVP
scope.

### III. Simulation-Only Trading Safety
The MVP MUST support backtesting, optimization, walk-forward analysis, paper
trading, simulated execution, mock orders, and simulated fills only. The MVP
MUST NOT execute real-money trades, connect order placement to live brokers,
support withdrawals, or enable live margin or leverage trading. Every
trading-related workflow MUST display appropriate disclaimers, including: This
is not financial advice. Backtests do not guarantee future performance. Paper
trading does not guarantee live trading results. Simulated results may differ
from real market execution. Users are responsible for all trading decisions.
The MVP does not execute real-money trades. Rationale: explicit safety limits
reduce product and user risk while preserving educational and analytical value.

### IV. AI Is Advisory Only
The AI assistant MAY generate strategy ideas, strategy JSON, explanations,
risk summaries, debugging help, result summaries, and improvement suggestions.
The AI assistant MUST NOT execute trades, start or stop bots automatically,
modify bots without explicit confirmation, override risk rules, hide warnings,
or present outputs as guaranteed profitable. All AI-generated strategy JSON MUST
be validated before saving, updating, backtesting, optimizing, walk-forward
analysis, or paper trading. Rationale: AI assistance must remain transparent,
reviewable, and subordinate to explicit user control.

### V. Provider-Adapter and Unified Market Architecture
The system MUST use a provider-adapter architecture so market-data and future
broker integrations remain isolated behind common interfaces. Provider
capabilities MUST include symbol search, symbol metadata, historical OHLCV,
latest price, supported timeframes, supported market types, and capability
reporting. Core strategy, backtesting, optimization, and paper trading logic
MUST NOT depend directly on any single provider implementation. The domain model
MUST use one unified market and symbol model across stock, etf, crypto, forex,
future, commodity, index, and option markets, with metadata fields populated
where available for symbol, display name, provider, market type, exchange,
base asset, quote asset, currency, timezone, tradable flag, intraday support,
shorting support, and provider-specific metadata. Rationale: a unified adapter
model enables extensibility without rewriting core trading logic.

### VI. Versioned No-Code Strategy Schema
All strategies MUST use a strict versioned JSON schema that remains compatible
with the no-code builder as the primary workflow. The schema MUST represent
version, name, description, market universe, provider, symbols, timeframe,
entry rules, exit rules, nested AND/OR logic, indicators, operators, risk
configuration, portfolio configuration, execution simulation settings, and
metadata. Every strategy feature accepted by the product MUST be representable
without requiring user-written code, though optional JSON inspection and manual
editing MAY exist as an advanced interface. Strategy validation MUST occur
before saving, updating, backtesting, optimization, walk-forward analysis, and
paper trading. Rationale: a strict versioned schema preserves interoperability,
validation, and builder-first usability.

### VII. Backtesting and Optimization Integrity
Backtesting MUST minimize misleading results by enforcing no lookahead bias, no
future data leakage, candle-by-candle simulation, modeled fees, modeled
slippage, configurable spread assumptions, tracked orders, tracked fills,
tracked trades, tracked signals, generated equity curves, drawdown analysis,
and benchmark comparison where feasible. Optimization and walk-forward analysis
MUST support parameter ranges, grid search, random search, train/test splits,
out-of-sample comparison, ranking by metric, and overfitting warnings. Reports
MUST disclose assumptions and MUST NOT present optimized outcomes as guaranteed
profitable. Rationale: trustworthy research tools depend on explicit
simulation discipline and anti-overfitting safeguards.

### VIII. Risk Engine Enforcement
A shared risk engine MUST be used by both backtesting and paper trading. Risk
controls MUST support at minimum max position size, max open positions, max
asset exposure, max market exposure, max daily loss, max drawdown kill switch,
trade cooldowns, stop loss, take profit, trailing stop, long-only versus
short-enabled mode, and position sizing rules. Risk checks MUST execute before
simulated orders are created and paper bots MUST remain controllable only by
explicit user action. Paper trading lifecycle states MUST include stopped,
running, paused, and error. Rationale: one enforced risk layer keeps research
and simulation behavior aligned and reduces unsafe strategy operation.

### IX. Local Persistence and Secret Safety
The MVP MUST use SQLite for local persistence. Allowed persistence domains
include settings, providers, symbol_watchlist, market_data_cache, strategies,
strategy_versions, backtests, backtest_trades, backtest_orders,
backtest_signals, optimization_runs, optimization_results,
walk_forward_runs, paper_accounts, paper_bots, paper_orders,
paper_positions, paper_trades, and bot_logs. The database MUST NOT contain
users, user_id, tenant_id, organization_id, subscriptions, or payments. API
keys MUST NOT be committed to source control. The project MUST provide
`.env.example`, load provider credentials from environment variables or local
settings, and MUST NOT request or store withdrawal-capable exchange
credentials. Live broker trading credentials remain out of scope for the MVP.
Rationale: local storage and secret hygiene are mandatory for a private,
single-user trading application.

### X. Testability, Usability, and Stack Consistency
Implementation MUST include automated tests for strategy schema validation,
provider normalization with a mock provider, indicator calculations, condition
evaluation, no-lookahead signal evaluation, risk checks, backtest metrics,
paper trading lifecycle, AI strategy JSON validation, and API smoke coverage.
The frontend MUST prioritize clear workflows and MUST provide, at minimum,
Dashboard, Market Browser, Strategy List, Strategy Builder, Strategy
Detail/Edit, AI Strategy Builder, Backtest Runner, Backtest Results,
Optimization, Walk-Forward Analysis, Paper Trading Dashboard, Bot Detail,
Portfolio, Orders, Positions, Logs, Settings, and Provider Settings screens.
Every risky or trading-related page MUST display an appropriate disclaimer.
Unless a future specification explicitly changes the stack, the default stack
MUST be Next.js App Router, Tailwind CSS, TradingView Lightweight Charts,
Recharts, FastAPI, SQLite, SQLAlchemy, Alembic, pandas, numpy, pandas-ta where
practical with custom fallbacks as needed, yfinance, ccxt, Alpha Vantage or
Twelve Data-compatible adapters, Polygon-compatible adapters, an OpenAI-
compatible API, `.env` configuration, and local background execution for MVP
paper trading. Rationale: consistent tooling and mandatory tests reduce defects
and keep the user experience coherent.

## Product and Architecture Constraints

The MVP product scope is limited to a local-first single-user AI quant trading
application with a no-code AI trading bot builder for stocks, ETFs, crypto,
forex, futures, commodities, indices, and options data where supported by the
selected provider. Required architecture decisions are non-negotiable:

- The system MUST prepare or include adapters for yfinance, CCXT, Alpha
  Vantage or Twelve Data-compatible APIs, a Polygon-compatible provider, and a
  mock provider for tests.
- Paper trading MUST be simulated locally with simulated accounts, orders,
  fills, positions, cash tracking, equity tracking, realized PnL, unrealized
  PnL, bot logs, and lifecycle state tracking.
- The no-code builder MUST support entry rules, exit rules, risk rules,
  portfolio rules, indicator conditions, position sizing, stop loss, take
  profit, trailing stop, time or session filters, volatility filters, and
  nested logic groups.
- The following items are explicitly out of scope for the MVP: login, signup,
  authentication, multi-user support, cloud accounts, teams, organizations,
  roles, permissions, subscriptions, payments, real-money live trading, broker
  order execution, withdrawals, tax reporting, and native mobile apps.

Any future proposal to introduce authentication, live trading, real broker
execution, multi-user accounts, or payments MUST be treated as a separate major
feature initiative rather than folded silently into MVP work.

## Development Workflow and Quality Gates

All future specifications, plans, tasks, and implementation work MUST prove
compliance with this constitution before approval.

- Specifications MUST state MVP boundaries, market/provider assumptions,
  disclaimers, and out-of-scope items when relevant.
- Plans MUST show how the provider-adapter architecture, unified market model,
  strategy schema validation, risk engine enforcement, and local-only storage
  are preserved.
- Tasks MUST avoid introducing auth, tenancy, cloud dependence, or live trading
  behavior unless a separate major feature formally supersedes this
  constitution.
- Code reviews MUST reject changes that bypass validation, risk checks,
  disclaimer placement, adapter boundaries, or test expectations.
- Database changes MUST preserve the single-user local-first model and MUST NOT
  introduce forbidden tables or columns.
- UI changes on risky trading surfaces MUST include applicable warnings and
  explicit user control points.
- Any ambiguity about compliance MUST be resolved in favor of the safer,
  narrower MVP interpretation.

## Governance

This constitution is the highest-priority governance document for the project
and supersedes conflicting planning or implementation preferences. Amendments
MUST be documented directly in this file, MUST include a clear rationale, and
MUST use semantic versioning for governance changes: MAJOR for incompatible
principle changes or removals, MINOR for new principles or materially expanded
requirements, and PATCH for clarifications that do not change intent. Every
specification, plan, task list, and implementation review MUST include an
explicit constitution compliance check. Any change that would introduce
authentication, multi-user support, payments, live broker execution, or other
currently out-of-scope platform concerns MUST be proposed and approved as a
separate major feature track before implementation begins.

**Version**: 1.0.0 | **Ratified**: 2026-11-13 | **Last Amended**: 2026-11-13
