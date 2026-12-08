# === Stage 29: Взвешенный рейтинг ===
# Project: ComicShelf
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Tuple


@dataclass(frozen=True)
class WeightedRating:
    """A weighted rating computed from several metrics with configurable weights."""

    metrics: Tuple[str, ...]
    weights: Tuple[float, ...]
    values: Dict[str, float]

    def __post_init__(self) -> None:
        if len(self.metrics) != len(self.weights):
            raise ValueError("metrics and weights must have the same length")
        if len(self.weights) != len(self.values):
            raise ValueError("metrics, weights, and values must align")
        if not all(w >= 0.0 for w in self.weights):
            raise ValueError("weights must be non-negative")
        self.metrics = tuple(self.metrics)
        self.weights = tuple(self.weights)
        self.values = dict(self.values)

    @classmethod
    def from_mapping(cls, mapping: Dict[str, float], weights: Dict[str, float]) -> "WeightedRating":
        metrics = tuple(mapping.keys())
        values = {k: mapping[k] for k in metrics}
        weights_tuple = tuple(weights[k] for k in metrics)
        return cls(metrics=metrics, weights=weights_tuple, values=values)

    @property
    def total_weight(self) -> float:
        return sum(self.weights)

    @property
    def is_normalized(self) -> bool:
        return abs(self.total_weight - 1.0) < 1e-9

    def weighted_sum(self) -> float:
        total = 0.0
        for metric, weight in zip(self.metrics, self.weights):
            total += self.values[metric] * weight
        if self.is_normalized:
            return total
        return total / self.total_weight if self.total_weight else 0.0

    def normalize(self) -> "WeightedRating":
        total = self.total_weight
        if total <= 0.0:
            return self
        normalized_weights = tuple(w / total for w in self.weights)
        return WeightedRating(
            metrics=self.metrics, weights=normalized_weights, values=dict(self.values)
        )

    def with_weight(self, metric: str, weight: float) -> "WeightedRating":
        new_weights = list(self.weights)
        for i, m in enumerate(self.metrics):
            if m == metric:
                new_weights[i] = weight
                break
        else:
            raise KeyError(f"unknown metric: {metric}")
        return WeightedRating(
            metrics=self.metrics, weights=tuple(new_weights), values=dict(self.values)
        )

    def components(self) -> List[Tuple[str, float, float, float]]:
        return [
            (metric, self.values[metric], self.weights[i], self.values[metric] * self.weights[i])
            for i, metric in enumerate(self.metrics)
        ]
