from app.backtesting.metrics import calculate_metrics
from app.backtesting.reports import build_reports
from app.backtesting.state import BacktestState


def sample_state() -> BacktestState:
    result = {
        "cash": 10250,
        "equity_curve": [10000, 10100, 10300, 10250],
        "orders": [{"fees": 2.5, "slippage": 1.0}, {"fees": 2.5, "slippage": 1.5}],
        "trades": [
            {"entry_price": 100, "exit_price": 110, "pnl": 10},
            {"entry_price": 120, "exit_price": 115, "pnl": -5},
        ],
        "signals": [
            {"timestamp": "2026-01", "entry": True, "exit": False},
            {"timestamp": "2026-01", "entry": False, "exit": False},
            {"timestamp": "2026-02", "entry": False, "exit": True},
            {"timestamp": "2026-02", "entry": False, "exit": False},
        ],
    }
    result.update(build_reports(BacktestState(result), "SPY"))
    return BacktestState(result)


def test_calculate_metrics_returns_expected_keys() -> None:
    metrics = calculate_metrics(sample_state())

    for key in [
        "total_return",
        "annualized_return",
        "max_drawdown",
        "sharpe_ratio",
        "sortino_ratio",
        "calmar_ratio",
        "win_rate",
        "loss_rate",
        "profit_factor",
        "average_trade",
        "average_win",
        "average_loss",
        "largest_win",
        "largest_loss",
        "number_of_trades",
        "exposure_time",
        "volatility",
        "fees_paid",
        "slippage_estimate",
    ]:
        assert key in metrics


def test_build_reports_returns_expected_datasets() -> None:
    state = sample_state()

    assert state.equity_curve
    assert state.drawdown_curve
    assert state.monthly_returns
    assert state.benchmark_comparison["benchmark_symbol"] == "SPY"
