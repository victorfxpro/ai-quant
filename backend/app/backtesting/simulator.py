from __future__ import annotations

from app.risk.engine import RiskEngine
from app.schemas.backtest import BacktestRequest


class BacktestSimulator:
    def __init__(self) -> None:
        self.risk_engine = RiskEngine()

    def run(self, request: BacktestRequest, strategy: dict, candles: list[dict], signals: list[dict]) -> dict:
        cash = request.initial_capital
        position = 0.0
        equity_curve: list[float] = []
        orders: list[dict] = []
        trades: list[dict] = []

        for index, candle in enumerate(candles):
            signal = signals[index] if index < len(signals) else {"entry": False, "exit": False}
            price = float(candle["close"])
            if signal["entry"] and position == 0:
                sized = self.risk_engine.size_position(
                    strategy.get("risk_config", {}).get("settings", {}).get("position_sizing_mode", "fixed_cash"),
                    equity=max(cash, request.initial_capital),
                    percentage=0.1,
                    cash=min(cash, request.initial_capital * 0.1),
                    quantity=1,
                    volatility=0.02,
                    risk_fraction=0.01,
                    price=price,
                )
                decision = self.risk_engine.evaluate(
                    quantity=sized,
                    max_quantity=1000,
                    asset_exposure=0.1,
                    max_asset_exposure=0.5,
                    market_exposure=0.1,
                    max_market_exposure=1.0,
                    open_positions=0 if position == 0 else 1,
                    max_open_positions=5,
                    day_pnl=0,
                    max_daily_loss=1000,
                    drawdown_pct=0,
                    max_drawdown_pct=50,
                    last_trade_index=None,
                    current_index=index,
                    cooldown_period=0,
                )
                if decision.allowed:
                    order = {"type": "market", "side": "buy", "price": price, "quantity": sized, "timestamp": candle.get("timestamp", index)}
                    orders.append(order)
                    cash -= sized * price
                    position += sized
            if signal["exit"] and position > 0:
                order = {"type": "market", "side": "sell", "price": price, "quantity": position, "timestamp": candle.get("timestamp", index)}
                orders.append(order)
                trades.append({"entry_price": orders[0]["price"] if orders else price, "exit_price": price, "quantity": position})
                cash += position * price
                position = 0.0
            equity_curve.append(cash + position * price)

        return {
            "cash": cash,
            "position": position,
            "equity_curve": equity_curve,
            "orders": orders,
            "trades": trades,
            "signals": signals,
        }
