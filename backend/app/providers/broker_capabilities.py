from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BrokerCapabilityContract:
    provider_name: str
    supported_assets: tuple[str, ...]
    supports_positions: bool = True
    supports_account_read: bool = True
    supports_order_execution: bool = False
