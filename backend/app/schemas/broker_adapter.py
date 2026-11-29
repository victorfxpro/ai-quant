from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class BrokerAdapterCapabilityView(BaseModel):
    model_config = ConfigDict(extra="forbid")

    provider_name: str
    supported_assets: list[str]
    supports_positions: bool = True
    supports_account_read: bool = True
    supports_order_execution: bool = False
