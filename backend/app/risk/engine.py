from __future__ import annotations

from dataclasses import dataclass

from app.risk.limits import check_max_asset_exposure, check_max_market_exposure, check_max_open_positions, check_max_position_size
from app.risk.rules import check_max_daily_loss, check_max_drawdown, check_trade_cooldown, hit_stop_loss, hit_take_profit, trailing_stop_price
from app.risk.sizing import fixed_cash, fixed_quantity, percent_of_equity, volatility_based


@dataclass
class RiskDecision:
    allowed: bool
    quantity: float
    reasons: list[str]


class RiskEngine:
    def size_position(self, mode: str, *, equity: float, percentage: float = 0.0, cash: float = 0.0, quantity: float = 0.0, volatility: float = 0.0, risk_fraction: float = 0.0, price: float) -> float:
        if mode == "percent_of_equity":
            return percent_of_equity(equity, percentage, price)
        if mode == "fixed_cash":
            return fixed_cash(cash, price)
        if mode == "fixed_quantity":
            return fixed_quantity(quantity)
        if mode == "volatility_based":
            return volatility_based(equity, volatility, risk_fraction, price)
        raise ValueError(f"Unsupported sizing mode: {mode}")

    def evaluate(self, *, quantity: float, max_quantity: float, asset_exposure: float, max_asset_exposure: float, market_exposure: float, max_market_exposure: float, open_positions: int, max_open_positions: int, day_pnl: float, max_daily_loss: float, drawdown_pct: float, max_drawdown_pct: float, last_trade_index: int | None, current_index: int, cooldown_period: int) -> RiskDecision:
        reasons: list[str] = []
        if not check_max_position_size(quantity, max_quantity):
            reasons.append("max_position_size")
        if not check_max_asset_exposure(asset_exposure, max_asset_exposure):
            reasons.append("max_asset_exposure")
        if not check_max_market_exposure(market_exposure, max_market_exposure):
            reasons.append("max_market_exposure")
        if not check_max_open_positions(open_positions, max_open_positions):
            reasons.append("max_open_positions")
        if not check_max_daily_loss(day_pnl, max_daily_loss):
            reasons.append("max_daily_loss")
        if not check_max_drawdown(drawdown_pct, max_drawdown_pct):
            reasons.append("max_drawdown")
        if not check_trade_cooldown(last_trade_index, current_index, cooldown_period):
            reasons.append("trade_cooldown")
        return RiskDecision(allowed=not reasons, quantity=quantity, reasons=reasons)

    def should_exit(self, *, entry_price: float, current_price: float, stop_loss_pct: float, take_profit_pct: float, trailing_stop_pct: float, highest_price: float, side: str = "long") -> dict[str, float | bool]:
        stop_hit = hit_stop_loss(entry_price, current_price, stop_loss_pct, side)
        take_profit_hit = hit_take_profit(entry_price, current_price, take_profit_pct, side)
        trailing_price = trailing_stop_price(highest_price, trailing_stop_pct)
        trailing_hit = current_price <= trailing_price if side == "long" else current_price >= trailing_price
        return {
            "stop_hit": stop_hit,
            "take_profit_hit": take_profit_hit,
            "trailing_price": trailing_price,
            "trailing_hit": trailing_hit,
        }
