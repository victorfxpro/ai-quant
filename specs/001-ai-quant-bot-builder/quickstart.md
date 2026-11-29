# Quickstart: Personal AI Quant Trading MVP

## Purpose

Validate the MVP end-to-end for local-first provider configuration, no-code strategy creation,
AI-assisted strategy generation, backtesting, optimization, walk-forward analysis, and paper
trading simulation.

## Prerequisites

- Local development environment for the frontend and backend applications
- Local SQLite database initialized for MVP tables
- Local environment variables configured from `.env.example`
- At least one supported provider configured with local credentials or settings
- Seed or accessible market data for at least one supported market type

## Validation Scenario 1: Configure providers and search markets

1. Start the backend service and frontend application locally.
2. Open the provider settings screen.
3. Configure at least one provider with local settings.
4. Open the market browser.
5. Search for symbols across at least three market types.
6. Preview metadata and sample market data for a selected symbol.

**Expected outcome**:
- Provider configuration saves locally.
- Symbol search returns normalized results.
- Unsupported markets or timeframes are clearly identified.
- No login, account creation, or cloud dependency is required.

## Validation Scenario 2: Build and validate a no-code strategy

1. Open the strategy builder.
2. Select market type, provider, symbols, and timeframe.
3. Configure entry rules, exit rules, and risk controls.
4. Validate the strategy.
5. Save the strategy.
6. Reopen, edit, duplicate, export, import, and delete strategy records.

**Expected outcome**:
- Validation blocks invalid definitions.
- Valid strategies persist locally.
- Import and export preserve schema compatibility.
- Risk disclaimers appear on strategy-related workflows where applicable.

## Validation Scenario 3: Generate a strategy with AI

1. Open the AI strategy builder.
2. Submit a natural-language strategy request.
3. Review the generated strategy, warnings, assumptions, and explanation.
4. Validate and save the generated strategy.
5. Request a variant or improvement suggestion.

**Expected outcome**:
- AI output conforms to the strategy schema or is rejected with actionable feedback.
- Explanations and warnings are visible before saving.
- AI does not alter bot state or execute trades.

## Validation Scenario 4: Run backtests and analysis

1. Open the backtest runner.
2. Select a saved strategy and test range.
3. Run a single-asset backtest.
4. Run a multi-asset or portfolio backtest.
5. Review metrics, trade history, order history, signal history, equity curve, and drawdown chart.
6. Run optimization with parameter ranges.
7. Run walk-forward analysis and compare in-sample versus out-of-sample outcomes.

**Expected outcome**:
- Reports show complete simulation outputs and warnings.
- Optimization ranks candidate results.
- Walk-forward analysis shows segment comparisons and overfitting warnings.
- Analysis respects no-lookahead and simulation-only constraints.

## Validation Scenario 5: Start and supervise paper trading

1. Create or select a paper account.
2. Start a paper bot from a validated strategy.
3. Observe bot logs, simulated orders, positions, cash, equity, and PnL.
4. Pause and resume the bot.
5. Manually close a paper position.
6. Stop the bot.

**Expected outcome**:
- Risk checks execute before simulated orders.
- Every bot decision is logged.
- Bot lifecycle transitions follow the expected state model.
- No live broker order execution occurs.

## References

- Strategy structure and validation rules: [data-model.md](./data-model.md)
- API contracts: [contracts/openapi.yaml](./contracts/openapi.yaml)
- Specification source: [spec.md](./spec.md)
- Implementation plan: [plan.md](./plan.md)
