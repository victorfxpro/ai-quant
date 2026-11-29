from __future__ import annotations

from collections import defaultdict
from datetime import datetime


def build_reports(state, benchmark_symbol: str | None = None) -> dict:
    equity_curve = state.equity_curve
    drawdown_curve: list[float] = []
    monthly_returns: dict[str, float] = defaultdict(float)
    running_peak = 0.0
    for signal, equity in zip(state.signals, equity_curve, strict=False):
        running_peak = max(running_peak, equity)
        drawdown_curve.append(((equity - running_peak) / running_peak) * 100 if running_peak else 0.0)
        timestamp = signal.get("timestamp")
        key = str(timestamp)
        monthly_returns[key] += equity
    benchmark_comparison = {
        "benchmark_symbol": benchmark_symbol,
        "buy_and_hold_return": equity_curve[-1] - equity_curve[0] if len(equity_curve) > 1 else 0.0,
    }
    return {
        "equity_curve": equity_curve,
        "drawdown_curve": drawdown_curve,
        "monthly_returns": dict(monthly_returns),
        "benchmark_comparison": benchmark_comparison,
    }
