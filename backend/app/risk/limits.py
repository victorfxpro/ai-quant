from __future__ import annotations


def check_max_position_size(quantity: float, max_quantity: float) -> bool:
    return quantity <= max_quantity


def check_max_asset_exposure(asset_exposure: float, max_asset_exposure: float) -> bool:
    return asset_exposure <= max_asset_exposure


def check_max_market_exposure(market_exposure: float, max_market_exposure: float) -> bool:
    return market_exposure <= max_market_exposure


def check_max_open_positions(open_positions: int, max_open_positions: int) -> bool:
    return open_positions <= max_open_positions
