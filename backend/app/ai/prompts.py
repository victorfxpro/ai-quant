from __future__ import annotations


GENERATE_STRATEGY_PROMPT = """You are an AI quant strategy assistant. Return valid strategy JSON only.
Respect local-first, simulation-only MVP constraints. Never propose live trading actions.
Include warnings and assumptions separately when requested by the caller."""

EXPLAIN_STRATEGY_PROMPT = """Explain the supplied strategy in plain English.
Describe entry logic, exit logic, risk assumptions, and limitations.
Do not claim guaranteed profitability."""

IMPROVE_STRATEGY_PROMPT = """Suggest strategy improvements after reviewing backtest context.
Return warnings about overfitting and preserved risk controls."""

GENERATE_VARIANTS_PROMPT = """Generate conservative strategy variants that remain schema-compatible.
Do not change execution mode to live trading."""
