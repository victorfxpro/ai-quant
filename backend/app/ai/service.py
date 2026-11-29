from __future__ import annotations

import copy

from app.ai.prompts import EXPLAIN_STRATEGY_PROMPT, GENERATE_STRATEGY_PROMPT, GENERATE_VARIANTS_PROMPT, IMPROVE_STRATEGY_PROMPT


class AIService:
    def generate_strategy(self, prompt: str, template: dict) -> dict:
        strategy = copy.deepcopy(template)
        strategy["name"] = f"AI: {prompt[:40]}" if prompt else strategy["name"]
        strategy.setdefault("metadata", {})["generated_from_prompt"] = prompt
        return {
            "strategy": strategy,
            "warnings": [
                "This is not financial advice.",
                "Backtests do not guarantee future performance.",
                "Paper trading does not guarantee live trading results.",
            ],
            "assumptions": [
                "The generated strategy is intended for simulation only.",
                "The user must validate provider, timeframe, and symbol compatibility.",
            ],
            "prompt_template": GENERATE_STRATEGY_PROMPT,
        }

    def explain_strategy(self, strategy: dict) -> dict:
        return {
            "explanation": "This strategy uses configured rule groups to open and close simulated positions based on market conditions.",
            "warnings": [
                "Simulated results may differ from real market execution.",
                "Users are responsible for all trading decisions.",
            ],
            "assumptions": ["The strategy schema is valid before explanation is returned."],
            "prompt_template": EXPLAIN_STRATEGY_PROMPT,
        }

    def improve_strategy(self, strategy: dict, backtest_summary: dict | None = None) -> dict:
        return {
            "improvements": [
                "Review position sizing if drawdown is higher than expected.",
                "Evaluate stricter exit rules to reduce downside volatility.",
            ],
            "warnings": ["Optimization and improvement suggestions may increase overfitting risk."],
            "assumptions": ["Backtest context is summarized accurately before improvement suggestions are generated."],
            "prompt_template": IMPROVE_STRATEGY_PROMPT,
        }

    def generate_variants(self, strategy: dict) -> dict:
        conservative = copy.deepcopy(strategy)
        conservative["name"] = f"{strategy.get('name', 'Strategy')} Conservative"
        aggressive = copy.deepcopy(strategy)
        aggressive["name"] = f"{strategy.get('name', 'Strategy')} Aggressive"
        return {
            "variants": [conservative, aggressive],
            "warnings": ["Variants still require schema validation and user review before use."],
            "assumptions": ["Variants inherit simulation-only execution constraints."],
            "prompt_template": GENERATE_VARIANTS_PROMPT,
        }
