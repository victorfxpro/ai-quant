from __future__ import annotations

from sqlalchemy.orm import Session

from app.models.backtests import BacktestRun
from app.models.strategy_versions import StrategyVersion
from app.schemas.backtest import BacktestRequest
from app.services.provider_service import ProviderService


class BacktestDataLoader:
    def __init__(self, db: Session):
        self.db = db
        self.provider_service = ProviderService(db)

    def load_strategy_version(self, request: BacktestRequest) -> StrategyVersion:
        strategy_version_id = request.strategy_version_id or request.strategy_id
        if strategy_version_id is None:
            raise ValueError("strategy_id or strategy_version_id is required")
        version = self.db.get(StrategyVersion, strategy_version_id)
        if version is None:
            raise ValueError(f"Strategy version {strategy_version_id} was not found")
        return version

    def load_market_data(self, request: BacktestRequest) -> list[dict]:
        provider = self.provider_service.get_provider(request.provider_name)
        symbol = request.symbol or "MOCK-USD"
        return provider.get_ohlcv(symbol, request.timeframe, limit=100)
