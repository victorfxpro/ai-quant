from __future__ import annotations

from app.engine.signal_engine import SignalEngine
from app.schemas.strategy import StrategyDefinition


class BacktestPipeline:
    def __init__(self) -> None:
        self.signal_engine = SignalEngine()

    def compute(self, strategy: StrategyDefinition, candles: list[dict]) -> dict:
        signals = self.signal_engine.generate(strategy, candles)
        return {"signals": signals, "candles": candles}
