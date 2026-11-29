# Data Model: Personal AI Quant Trading MVP

## Overview

This feature uses a local-only relational data model for settings, providers, normalized symbols,
strategy definitions, analysis runs, and paper trading state. No user, tenant, or organization
entities are permitted in MVP scope.

## Entities

### Setting
- **Purpose**: Stores local application preferences and operational configuration.
- **Key Fields**:
  - `key`
  - `value`
  - `category`
  - `updated_at`
- **Validation Rules**:
  - Keys MUST be unique within the local database.
  - Sensitive values SHOULD reference secure local handling policies rather than being duplicated broadly.
- **Relationships**:
  - May be referenced by provider configuration and application startup logic.

### ProviderConfiguration
- **Purpose**: Stores local market data provider settings and capability metadata.
- **Key Fields**:
  - `id`
  - `provider_name`
  - `enabled`
  - `priority`
  - `market_types_supported`
  - `timeframes_supported`
  - `credential_reference`
  - `base_url_override`
  - `rate_limit_notes`
  - `created_at`
  - `updated_at`
- **Validation Rules**:
  - Provider names MUST map to supported adapters.
  - Disabled providers MUST NOT be used for new execution requests.
- **Relationships**:
  - Referenced by market data requests, strategies, backtests, and paper bots.

### MarketSymbol
- **Purpose**: Normalized symbol metadata across market types.
- **Key Fields**:
  - `id`
  - `symbol`
  - `display_name`
  - `provider_name`
  - `market_type`
  - `exchange`
  - `currency`
  - `timezone`
  - `tradable`
  - `supports_intraday`
  - `supports_shorting`
  - `provider_metadata`
  - `last_refreshed_at`
- **Validation Rules**:
  - `market_type` MUST be one of stock, etf, crypto, forex, future, commodity, index, option.
  - Symbols MUST remain unique per provider and exchange context.
- **Relationships**:
  - Referenced by watchlists, strategy universes, backtests, and paper positions.

### SymbolWatchlistEntry
- **Purpose**: Stores locally tracked symbols for quick user access.
- **Key Fields**:
  - `id`
  - `symbol_id`
  - `label`
  - `notes`
  - `created_at`
- **Relationships**:
  - Belongs to one `MarketSymbol`.

### MarketDataCacheEntry
- **Purpose**: Stores cached market data payloads for preview, analysis, and simulation workflows.
- **Key Fields**:
  - `id`
  - `provider_name`
  - `symbol_ref`
  - `market_type`
  - `timeframe`
  - `data_start`
  - `data_end`
  - `payload_ref`
  - `cache_status`
  - `cached_at`
  - `expires_at`
- **Validation Rules**:
  - Cache entries MUST declare timeframe and range boundaries.
- **Relationships**:
  - Supports backtests, previews, optimization, and paper trading.

### Strategy
- **Purpose**: Root saved strategy record used by builder, AI, analysis, and bots.
- **Key Fields**:
  - `id`
  - `name`
  - `description`
  - `schema_version`
  - `current_version_id`
  - `status`
  - `created_at`
  - `updated_at`
- **Validation Rules**:
  - Strategy root record MUST point to a valid current version.
- **Relationships**:
  - Has many `StrategyVersion` records.
  - Referenced by backtests, optimization runs, walk-forward runs, and paper bots.

### StrategyVersion
- **Purpose**: Immutable or append-only snapshot of a strategy definition and validation result.
- **Key Fields**:
  - `id`
  - `strategy_id`
  - `version_number`
  - `strategy_json`
  - `source_type`
  - `validation_status`
  - `validation_errors`
  - `assumptions`
  - `created_at`
- **Validation Rules**:
  - `strategy_json` MUST conform to the versioned schema before downstream use.
  - Invalid versions MAY be stored for debugging but MUST NOT run in analysis or bots.
- **Relationships**:
  - Belongs to one `Strategy`.

### AIArtifact
- **Purpose**: Captures AI-generated strategy proposals, explanations, variants, and improvement suggestions for local auditability and later review.
- **Key Fields**:
  - `id`
  - `strategy_id` (nullable)
  - `artifact_type`
  - `input_prompt`
  - `output_json`
  - `output_text`
  - `warnings`
  - `assumptions`
  - `validation_status`
  - `created_at`
- **Validation Rules**:
  - `artifact_type` MUST distinguish generated strategies, explanations, improvements, and variants.
  - `output_json` MUST be schema-validated before it can be promoted into a saved strategy version.
- **Relationships**:
  - May reference a `Strategy`.

### BacktestRun
- **Purpose**: Stores one executed backtest request and aggregate outputs.
- **Key Fields**:
  - `id`
  - `strategy_version_id`
  - `provider_name`
  - `market_scope`
  - `date_range_start`
  - `date_range_end`
  - `initial_capital`
  - `benchmark_symbol`
  - `status`
  - `summary_metrics`
  - `assumptions`
  - `warnings`
  - `created_at`
  - `completed_at`
- **Relationships**:
  - Has many `BacktestTrade`, `BacktestOrder`, and `BacktestSignal` records.

### BacktestOrder
- **Purpose**: Captures simulated order lifecycle during a backtest.
- **Key Fields**:
  - `id`
  - `backtest_id`
  - `symbol_ref`
  - `order_type`
  - `side`
  - `quantity`
  - `requested_price`
  - `filled_price`
  - `status`
  - `submitted_at`
  - `filled_at`
  - `reason`
- **Relationships**:
  - Belongs to one `BacktestRun`.

### BacktestTrade
- **Purpose**: Captures completed simulated trades from a backtest.
- **Key Fields**:
  - `id`
  - `backtest_id`
  - `symbol_ref`
  - `entry_time`
  - `exit_time`
  - `entry_price`
  - `exit_price`
  - `quantity`
  - `fees`
  - `slippage`
  - `gross_pnl`
  - `net_pnl`
  - `return_pct`
  - `holding_period`
- **Relationships**:
  - Belongs to one `BacktestRun`.

### BacktestSignal
- **Purpose**: Stores evaluated signals and rule outcomes for auditability.
- **Key Fields**:
  - `id`
  - `backtest_id`
  - `symbol_ref`
  - `timestamp`
  - `signal_type`
  - `rule_path`
  - `indicator_snapshot`
  - `decision_summary`
- **Relationships**:
  - Belongs to one `BacktestRun`.

### OptimizationRun
- **Purpose**: Stores one optimization request and summary outcome.
- **Key Fields**:
  - `id`
  - `strategy_version_id`
  - `search_type`
  - `ranking_metric`
  - `parameter_space`
  - `train_test_policy`
  - `status`
  - `warnings`
  - `created_at`
  - `completed_at`
- **Relationships**:
  - Has many `OptimizationResult` records.

### OptimizationResult
- **Purpose**: Stores one evaluated parameter candidate.
- **Key Fields**:
  - `id`
  - `optimization_run_id`
  - `parameter_set`
  - `in_sample_metrics`
  - `out_of_sample_metrics`
  - `rank`
  - `overfitting_flags`
- **Relationships**:
  - Belongs to one `OptimizationRun`.

### WalkForwardRun
- **Purpose**: Stores segmented walk-forward evaluation results.
- **Key Fields**:
  - `id`
  - `strategy_version_id`
  - `window_definition`
  - `ranking_metric`
  - `segment_results`
  - `warnings`
  - `created_at`
  - `completed_at`
- **Relationships**:
  - May reference optimization outputs by strategy version and parameter context.

### PaperAccount
- **Purpose**: Represents a simulated local trading account.
- **Key Fields**:
  - `id`
  - `name`
  - `base_currency`
  - `starting_cash`
  - `current_cash`
  - `current_equity`
  - `status`
  - `created_at`
  - `updated_at`
- **Relationships**:
  - Has many `PaperBot`, `PaperOrder`, `PaperPosition`, and `PaperTrade` records.

### PaperBot
- **Purpose**: Represents a scheduled simulated trading bot.
- **Key Fields**:
  - `id`
  - `paper_account_id`
  - `strategy_version_id`
  - `provider_name`
  - `status`
  - `evaluation_schedule`
  - `last_evaluated_at`
  - `last_error`
  - `created_at`
  - `updated_at`
- **Validation Rules**:
  - Status MUST be one of stopped, running, paused, error.
- **Relationships**:
  - Belongs to one `PaperAccount`.
  - Has many `PaperOrder`, `PaperPosition`, `PaperTrade`, and `BotLogEntry` records.

### PaperOrder
- **Purpose**: Stores simulated order requests in paper trading.
- **Key Fields**:
  - `id`
  - `paper_account_id`
  - `paper_bot_id`
  - `symbol_ref`
  - `order_type`
  - `side`
  - `quantity`
  - `requested_price`
  - `filled_price`
  - `status`
  - `submitted_at`
  - `filled_at`
  - `risk_check_snapshot`
- **Relationships**:
  - Belongs to one `PaperBot` and one `PaperAccount`.

### PaperPosition
- **Purpose**: Tracks open and closed simulated holdings.
- **Key Fields**:
  - `id`
  - `paper_account_id`
  - `paper_bot_id`
  - `symbol_ref`
  - `side`
  - `quantity`
  - `average_entry_price`
  - `market_value`
  - `realized_pnl`
  - `unrealized_pnl`
  - `status`
  - `opened_at`
  - `closed_at`
- **Relationships**:
  - Belongs to one `PaperAccount` and optionally one `PaperBot`.

### PaperTrade
- **Purpose**: Stores completed simulated executions for paper trading.
- **Key Fields**:
  - `id`
  - `paper_account_id`
  - `paper_bot_id`
  - `paper_order_id`
  - `symbol_ref`
  - `executed_at`
  - `price`
  - `quantity`
  - `fees`
  - `slippage`
  - `realized_pnl_effect`
- **Relationships**:
  - Belongs to one account, bot, and originating order.

### BotLogEntry
- **Purpose**: Captures every bot lifecycle transition, decision, warning, and simulated action.
- **Key Fields**:
  - `id`
  - `paper_bot_id`
  - `paper_account_id`
  - `level`
  - `event_type`
  - `message`
  - `context_payload`
  - `created_at`
- **Relationships**:
  - Belongs to one `PaperBot` and one `PaperAccount`.

## State Transitions

### Strategy Version Validation State
- `draft` → `valid`
- `draft` → `invalid`
- `invalid` → `valid` after correction and revalidation

### Backtest and Analysis Run State
- `queued` → `running` → `completed`
- `queued` → `running` → `failed`
- `queued` → `cancelled`

### Paper Bot Lifecycle
- `stopped` → `running`
- `running` → `paused`
- `paused` → `running`
- `running` → `stopped`
- `paused` → `stopped`
- `running` or `paused` → `error`
- `error` → `stopped` after user acknowledgement or reset
