from __future__ import annotations

from collections.abc import Sequence
from math import sqrt


def _returns_from_equity_curve(equity_curve: Sequence[float]) -> list[float]:
    returns: list[float] = []
    for previous, current in zip(equity_curve, equity_curve[1:], strict=False):
        if previous == 0:
            returns.append(0.0)
        else:
            returns.append((current - previous) / previous)
    return returns


def _safe_mean(values: Sequence[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def _safe_std(values: Sequence[float]) -> float:
    if not values:
        return 0.0
    mean = _safe_mean(values)
    variance = sum((value - mean) ** 2 for value in values) / len(values)
    return sqrt(variance)


def calculate_metrics(state) -> dict[str, float]:
    equity_curve = state.equity_curve
    trades = state.trades
    returns = _returns_from_equity_curve(equity_curve)
    total_return = ((equity_curve[-1] - equity_curve[0]) / equity_curve[0]) * 100 if len(equity_curve) > 1 and equity_curve[0] else 0.0
    annualized_return = _safe_mean(returns) * 252 * 100 if returns else 0.0
    running_peak = 0.0
    max_drawdown = 0.0
    for value in equity_curve:
        running_peak = max(running_peak, value)
        if running_peak:
            max_drawdown = min(max_drawdown, (value - running_peak) / running_peak)
    avg_return = _safe_mean(returns)
    volatility = _safe_std(returns) * 100
    negative_returns = [value for value in returns if value < 0]
    profit_values = [trade.get("pnl", trade.get("exit_price", 0) - trade.get("entry_price", 0)) for trade in trades]
    wins = [value for value in profit_values if value > 0]
    losses = [value for value in profit_values if value < 0]
    gross_profit = sum(wins)
    gross_loss = abs(sum(losses))
    sharpe = (avg_return / _safe_std(returns)) * sqrt(252) if _safe_std(returns) else 0.0
    sortino = (avg_return / _safe_std(negative_returns)) * sqrt(252) if _safe_std(negative_returns) else 0.0
    calmar = (annualized_return / abs(max_drawdown * 100)) if max_drawdown else 0.0
    return {
        "total_return": total_return,
        "annualized_return": annualized_return,
        "max_drawdown": abs(max_drawdown) * 100,
        "sharpe_ratio": sharpe,
        "sortino_ratio": sortino,
        "calmar_ratio": calmar,
        "win_rate": (len(wins) / len(trades) * 100) if trades else 0.0,
        "loss_rate": (len(losses) / len(trades) * 100) if trades else 0.0,
        "profit_factor": (gross_profit / gross_loss) if gross_loss else float(gross_profit > 0),
        "average_trade": _safe_mean(profit_values),
        "average_win": _safe_mean(wins),
        "average_loss": _safe_mean(losses),
        "largest_win": max(wins) if wins else 0.0,
        "largest_loss": min(losses) if losses else 0.0,
        "number_of_trades": float(len(trades)),
        "exposure_time": float(sum(1 for value in equity_curve if value > 0)),
        "volatility": volatility,
        "fees_paid": float(sum(order.get("fees", 0.0) for order in state.orders)),
        "slippage_estimate": float(sum(order.get("slippage", 0.0) for order in state.orders)),
    }
