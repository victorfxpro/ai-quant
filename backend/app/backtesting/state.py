from __future__ import annotations


class BacktestState:
    def __init__(self, result: dict):
        self.result = result

    @property
    def cash(self) -> float:
        return float(self.result.get("cash", 0.0))

    @property
    def equity_curve(self) -> list[float]:
        return list(self.result.get("equity_curve", []))

    @property
    def orders(self) -> list[dict]:
        return list(self.result.get("orders", []))

    @property
    def trades(self) -> list[dict]:
        return list(self.result.get("trades", []))

    @property
    def signals(self) -> list[dict]:
        return list(self.result.get("signals", []))

    @property
    def drawdown_curve(self) -> list[float]:
        return list(self.result.get("drawdown_curve", []))

    @property
    def monthly_returns(self) -> dict:
        return dict(self.result.get("monthly_returns", {}))

    @property
    def benchmark_comparison(self) -> dict:
        return dict(self.result.get("benchmark_comparison", {}))
