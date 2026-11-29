from __future__ import annotations

import math


def percent_of_equity(equity: float, percentage: float, price: float) -> float:
    if price <= 0:
        raise ValueError("price must be positive")
    return (equity * percentage) / price


def fixed_cash(cash: float, price: float) -> float:
    if price <= 0:
        raise ValueError("price must be positive")
    return cash / price


def fixed_quantity(quantity: float) -> float:
    if quantity < 0:
        raise ValueError("quantity cannot be negative")
    return quantity


def volatility_based(equity: float, volatility: float, risk_fraction: float, price: float) -> float:
    if price <= 0:
        raise ValueError("price must be positive")
    if volatility <= 0:
        raise ValueError("volatility must be positive")
    return (equity * risk_fraction) / (volatility * price)
