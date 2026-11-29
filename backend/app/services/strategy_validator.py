from __future__ import annotations

from pydantic import ValidationError

from app.schemas.strategy import StrategyDefinition


class StrategyValidationResult(dict):
    @property
    def valid(self) -> bool:
        return bool(self.get("valid"))


class StrategyValidator:
    def validate(self, payload: dict) -> StrategyValidationResult:
        try:
            strategy = StrategyDefinition.model_validate(payload)
        except ValidationError as exc:
            return StrategyValidationResult(valid=False, errors=self._normalize_errors(exc.errors()))
        except ValueError as exc:
            return StrategyValidationResult(valid=False, errors=[{"msg": str(exc)}])

        return StrategyValidationResult(valid=True, strategy=strategy.model_dump(), errors=[])

    def _normalize_errors(self, errors: list[dict]) -> list[dict]:
        normalized: list[dict] = []
        for error in errors:
            item = dict(error)
            ctx = item.get("ctx")
            if isinstance(ctx, dict):
                item["ctx"] = {
                    key: (str(value) if isinstance(value, Exception) else value)
                    for key, value in ctx.items()
                }
            normalized.append(item)
        return normalized
