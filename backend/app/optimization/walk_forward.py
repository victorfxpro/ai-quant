from __future__ import annotations

from app.optimization.overfitting import detect_overfitting
from app.optimization.parameter_space import ParameterSpaceDiscovery
from app.optimization.search import OptimizationSearch
from app.schemas.optimization import OptimizationRequest
from app.schemas.walk_forward import WalkForwardRequest
from app.services.backtest_service import BacktestService


class WalkForwardAnalyzer:
    def __init__(self, backtest_service: BacktestService):
        self.backtest_service = backtest_service
        self.parameter_space = ParameterSpaceDiscovery()
        self.search = OptimizationSearch(backtest_service)

    def split_windows(self, total_points: int, train_window: int, test_window: int, step: int) -> list[tuple[int, int, int, int]]:
        windows: list[tuple[int, int, int, int]] = []
        start = 0
        while start + train_window + test_window <= total_points:
            train_start = start
            train_end = start + train_window
            test_start = train_end
            test_end = test_start + test_window
            windows.append((train_start, train_end, test_start, test_end))
            start += step
        return windows

    def analyze(self, request: WalkForwardRequest, strategy: dict) -> dict:
        discovered = self.parameter_space.discover(strategy)
        optimization_request = OptimizationRequest(
            strategy_version_id=request.strategy_version_id,
            search_type="grid",
            ranking_metric=request.ranking_metric,
            parameter_ranges=discovered[:3],
            train_ratio=0.7,
        )
        windows = self.split_windows(100, request.train_window, request.test_window, request.step)
        segment_results: list[dict] = []
        all_warnings: list[str] = []
        for index, window in enumerate(windows, start=1):
            results = self.search.grid_search(optimization_request, strategy, optimization_request.parameter_ranges)
            best = results[0] if results else {"in_sample_metrics": {request.ranking_metric: 0}, "out_of_sample_metrics": {request.ranking_metric: 0}, "parameter_set": {}, "rank": 1}
            in_sample = best["in_sample_metrics"].get(request.ranking_metric, 0)
            out_of_sample = best["out_of_sample_metrics"].get(request.ranking_metric, 0)
            warnings = detect_overfitting(in_sample, out_of_sample)
            all_warnings.extend(warnings)
            segment_results.append(
                {
                    "segment": index,
                    "train_window": {"start": window[0], "end": window[1]},
                    "test_window": {"start": window[2], "end": window[3]},
                    "best_parameters": best["parameter_set"],
                    "in_sample_metrics": best["in_sample_metrics"],
                    "out_of_sample_metrics": best["out_of_sample_metrics"],
                    "warnings": warnings,
                }
            )
        return {"segment_results": segment_results, "warnings": sorted(set(all_warnings))}
