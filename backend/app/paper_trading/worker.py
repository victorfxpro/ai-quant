from __future__ import annotations

from sqlalchemy.orm import Session

from app.paper_trading.bots import PaperBotService
from app.paper_trading.execution import PaperExecutionService


class PaperWorker:
    def __init__(self, db: Session):
        self.db = db
        self.bot_service = PaperBotService(db)
        self.execution = PaperExecutionService(db)

    def evaluate_running_bots(self) -> list[int]:
        executed: list[int] = []
        for bot in self.bot_service.list_bots():
            if bot.status != "running":
                continue
            executed.append(bot.id)
        return executed
