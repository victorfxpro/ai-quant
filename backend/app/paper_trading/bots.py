from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.paper_bots import PaperBot


class PaperBotService:
    def __init__(self, db: Session):
        self.db = db

    def list_bots(self) -> list[PaperBot]:
        return list(self.db.scalars(select(PaperBot).order_by(PaperBot.created_at.asc())))

    def create_bot(self, paper_account_id: int, strategy_version_id: int, provider_name: str, evaluation_schedule: str = "1m") -> PaperBot:
        bot = PaperBot(
            paper_account_id=paper_account_id,
            strategy_version_id=strategy_version_id,
            provider_name=provider_name,
            status="stopped",
            evaluation_schedule=evaluation_schedule,
        )
        self.db.add(bot)
        self.db.commit()
        self.db.refresh(bot)
        return bot

    def get_bot(self, paper_bot_id: int) -> PaperBot:
        bot = self.db.get(PaperBot, paper_bot_id)
        if bot is None:
            raise ValueError(f"Paper bot {paper_bot_id} was not found")
        return bot

    def transition(self, paper_bot_id: int, status: str) -> PaperBot:
        bot = self.get_bot(paper_bot_id)
        if status not in {"stopped", "running", "paused", "error"}:
            raise ValueError(f"Unsupported bot status: {status}")
        bot.status = status
        if status == "running":
            bot.last_evaluated_at = datetime.now(timezone.utc)
        self.db.commit()
        self.db.refresh(bot)
        return bot
