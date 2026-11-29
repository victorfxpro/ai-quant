from __future__ import annotations


def check_max_daily_loss(day_pnl: float, max_daily_loss: float) -> bool:
    return day_pnl >= -abs(max_daily_loss)


def check_max_drawdown(drawdown_pct: float, max_drawdown_pct: float) -> bool:
    return drawdown_pct <= max_drawdown_pct


def hit_stop_loss(entry_price: float, current_price: float, stop_loss_pct: float, side: str = "long") -> bool:
    if side == "short":
        return current_price >= entry_price * (1 + stop_loss_pct / 100)
    return current_price <= entry_price * (1 - stop_loss_pct / 100)


def hit_take_profit(entry_price: float, current_price: float, take_profit_pct: float, side: str = "long") -> bool:
    if side == "short":
        return current_price <= entry_price * (1 - take_profit_pct / 100)
    return current_price >= entry_price * (1 + take_profit_pct / 100)


def trailing_stop_price(highest_price: float, trailing_stop_pct: float) -> float:
    return highest_price * (1 - trailing_stop_pct / 100)


def check_trade_cooldown(last_trade_index: int | None, current_index: int, cooldown_period: int) -> bool:
    if last_trade_index is None:
        return True
    return (current_index - last_trade_index) >= cooldown_period
