from __future__ import annotations


def detect_overfitting(in_sample_score: float, out_of_sample_score: float) -> list[str]:
    warnings: list[str] = []
    if out_of_sample_score < in_sample_score:
        warnings.append("out_of_sample_underperforming")
    if in_sample_score and out_of_sample_score / in_sample_score < 0.8:
        warnings.append("large_train_test_gap")
    return warnings
