# === Stage 18: Общая сводка ===
# Project: ComicShelf
from collections import Counter


def summarize_issues(issues):
    """Return a summary of the given issue records.

    The summary contains the total number of issues, the distribution of
    issues by number, and the most recent issues. An issue is considered
    more recent when it has a higher number, or the same number but a more
    recent state.
    """
    total = len(issues)

    by_number = Counter(
        issue["number"] for issue in issues if "number" in issue
    )

    recent = sorted(
        issues,
        key=lambda issue: (issue.get("number", 0), _state_rank(issue)),
        reverse=True,
    )
    latest = recent[:5] if total else []

    return {
        "total": total,
        "by_number": dict(sorted(by_number.items())),
        "latest": latest,
    }


def _state_rank(issue):
    """Return an integer that orders issue states from old to new."""
    ranking = {
        "ordered": 0,
        "in_progress": 1,
        "ongoing": 2,
        "hiatus": 3,
        "planned": 4,
    }
    return ranking.get(issue.get("state", ""), 0)


def summarize_by_state(issues):
    """Return a Counter of issue states.

    Issues without a state are grouped under the key 'unknown'.
    """
    states = Counter(
        "unknown" if not issue.get("state") else issue["state"]
        for issue in issues
    )
    return states


def most_recent_issue(issues):
    """Return the most recent issue record, or None when the list is empty."""
    if not issues:
        return None
    return max(
        issues,
        key=lambda issue: (issue.get("number", 0), _state_rank(issue)),
    )
