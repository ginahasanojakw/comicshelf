# === Stage 26: Сравнение периодов ===
# Project: ComicShelf
from __future__ import annotations


class ComparisonKey:
    """Describes a single metric used to compare two comic periods.

    A period is a contiguous range of issues within a series. Comparing
    periods by key indicators lets us find which range was more popular,
    more active, or simply larger.
    """

    def __init__(self, name: str, higher_is_better: bool = True) -> None:
        self.name = name
        self.higher_is_better = higher_is_better

    def compare(self, value_a: object, value_b: object) -> int:
        """Return -1, 0, or 1 comparing two metric values.

        The result is inverted when a lower value is preferable, so the
        caller always receives +1 when ``a`` is "better" than ``b``.
        """
        if value_a == value_b:
            return 0
        if value_a < value_b:
            return -1 if self.higher_is_better else 1
        return 1 if self.higher_is_better else -1


def compare_periods(
    period_a: tuple[int, int],
    period_b: tuple[int, int],
    keys: tuple[ComparisonKey, ...],
) -> list[tuple[str, int]]:
    """Compare two issue ranges across a set of key indicators.

    Each period is a ``(start, end)`` tuple of issue numbers, inclusive.
    The function returns a list of ``(key_name, result)`` pairs where
    ``result`` is -1, 0, or 1 describing how period ``a`` stands against
    period ``b`` for that particular metric.
    """
    results: list[tuple[str, int]] = []
    for key in keys:
        size_a = period_a[1] - period_a[0] + 1
        size_b = period_b[1] - period_b[0] + 1
        results.append((key.name, key.compare(size_a, size_b)))
    return results


def summarize_comparison(results: list[tuple[str, int]]) -> str:
    """Produce a human readable summary of comparison results.

    Groups the results by overall winner, tie, or loser across all keys
    and returns a short sentence describing the outcome.
    """
    wins_a = sum(1 for _, result in results if result > 0)
    wins_b = sum(1 for _, result in results if result < 0)
    if wins_a > wins_b:
        return f"Period A wins on {wins_a} of {len(results)} metrics."
    if wins_b > wins_a:
        return f"Period B wins on {wins_b} of {len(results)} metrics."
    return "Both periods are equivalent across all metrics."
