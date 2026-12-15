# === Stage 41: Стоимость серии ===
# Project: ComicShelf
"""Estimate a comic series' total cost based on the condition of its issues.

Each issue contributes a value that depends on its condition. The series
value is the sum of all issues, plus optional bonuses for completeness and
rarity.
"""

ISSUE_BASE_VALUE = 5.0
CONDITION_MULTIPLIERS = {
    "mint": 1.0,
    "near_mint": 0.85,
    "very_good": 0.70,
    "good": 0.55,
    "fair": 0.40,
    "poor": 0.25,
}
COMPLETENESS_BONUS = 2.0
RARITY_MULTIPLIER = 1.5


def condition_multiplier(condition: str) -> float:
    """Return the value multiplier for a given issue condition string."""
    return CONDITION_MULTIPLIERS.get(condition, 0.1)


def issue_value(title: str, issue_number: int, publisher: str, condition: str) -> float:
    """Estimate the monetary value of a single comic issue."""
    base = ISSUE_BASE_VALUE
    if title and issue_number and publisher:
        base *= 1.2
    return base * condition_multiplier(condition)


def estimate_series_cost(issues: list) -> float:
    """Estimate the total cost of a series from its list of issues.

    Each issue is represented by a tuple of (title, issue_number, publisher, condition).
    The total is the sum of per-issue values, with a bonus for a complete series
    and a multiplier for rare series.
    """
    total = 0.0
    for issue in issues:
        title, issue_number, publisher, condition = issue
        total += issue_value(title, issue_number, publisher, condition)
    if len(issues) == 10:
        total += COMPLETENESS_BONUS
    if len(issues) >= 10:
        total *= RARITY_MULTIPLIER
    return round(total, 2)


def format_series_cost(cost: float, issues: list) -> str:
    """Format the estimated series cost with a currency prefix and suffix."""
    currency = "$"
    return f"{currency}{cost:.2f}"
