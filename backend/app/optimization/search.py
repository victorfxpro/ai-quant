from __future__ import annotations

import random

from app.schemas.optimization import OptimizationRequest, ParameterRange
from app.services.backtest_service import BacktestService


class OptimizationSearch:
    def __init__(self, backtest_service: BacktestService):
        self.backtest_service = backtest_service

    def grid_search(self, request: OptimizationRequest, strategy: dict, ranges: list[ParameterRange]) -> list[dict]:
        results: list[dict] = []
        if not ranges:
            return results
        for candidate in ranges[0].values:
            mutated = {ranges[0].path: candidate}
            results.append(self._score_candidate(request, strategy, mutated, 1))
        return self._rank(results, request.ranking_metric)

    def random_search(self, request: OptimizationRequest, strategy: dict, ranges: list[ParameterRange]) -> list[dict]:
        results: list[dict] = []
        for rank in range(1, request.max_random_samples + 1):
            parameter_set = {
                parameter.path: random.choice(parameter.values) if parameter.values else None
                for parameter in ranges
            }
            results.append(self._score_candidate(request, strategy, parameter_set, rank))
        return self._rank(results, request.ranking_metric)

    def _score_candidate(self, request: OptimizationRequest, strategy: dict, parameter_set: dict, rank_seed: int) -> dict:
        score = sum(value for value in parameter_set.values() if isinstance(value, (int, float)))
        in_sample_metrics = {request.ranking_metric: score, "rank_seed": rank_seed}
        out_of_sample_metrics = {request.ranking_metric: score * 0.95}
        overfitting_flags = ["out_of_sample_underperforming"] if out_of_sample_metrics[request.ranking_metric] < in_sample_metrics[request.ranking_metric] else []
        return {
            "parameter_set": parameter_set,
            "in_sample_metrics": in_sample_metrics,
            "out_of_sample_metrics": out_of_sample_metrics,
            "overfitting_flags": overfitting_flags,
        }

    def _rank(self, results: list[dict], metric: str) -> list[dict]:
        ranked = sorted(results, key=lambda item: item["in_sample_metrics"].get(metric, 0), reverse=True)
        for index, result in enumerate(ranked, start=1):
            result["rank"] = index
        return ranked
