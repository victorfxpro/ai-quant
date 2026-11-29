from fastapi import FastAPI

from app.config import settings
from app.routes.health import router as health_router
from app.routes.market_data import router as market_data_router
from app.routes.ai import router as ai_router
from app.routes.backtests import router as backtests_router
from app.routes.bot_logs import router as bot_logs_router
from app.routes.markets import router as markets_router
from app.routes.optimization import router as optimization_router
from app.routes.paper_accounts import router as paper_accounts_router
from app.routes.paper_bots import router as paper_bots_router
from app.routes.paper_orders import router as paper_orders_router
from app.routes.paper_positions import router as paper_positions_router
from app.routes.portfolio import router as portfolio_router
from app.routes.providers import router as providers_router
from app.routes.strategies import router as strategies_router
from app.routes.walk_forward import router as walk_forward_router

app = FastAPI(title=settings.app_name)
app.include_router(health_router)
app.include_router(providers_router)
app.include_router(markets_router)
app.include_router(market_data_router)
app.include_router(strategies_router)
app.include_router(backtests_router)
app.include_router(optimization_router)
app.include_router(walk_forward_router)
app.include_router(ai_router)
app.include_router(paper_accounts_router)
app.include_router(paper_bots_router)
app.include_router(paper_orders_router)
app.include_router(paper_positions_router)
app.include_router(portfolio_router)
app.include_router(bot_logs_router)
