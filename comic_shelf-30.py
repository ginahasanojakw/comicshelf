# === Stage 30: Рекомендации ===
# Project: ComicShelf
from collections import Counter


def analyze_series(genera):
    """Return a dict describing the distribution of comic series by genre."""
    counts = Counter(genera)
    total = sum(counts.values())
    percentages = {genre: round(count * 100 / total, 1) for genre, count in counts.items()}
    return {"counts": dict(counts), "total": total, "percentages": percentages}


def find_most_active_issues(issues, limit=5):
    """Return the titles with the most published issues, sorted by activity."""
    activity = Counter(issue["title"] for issue in issues)
    return [title for title, _ in activity.most_common(limit)]


def suggest_next_action(data):
    """
    Provide a recommendation for the next action based on the current dataset.

    Parameters
    ----------
    data : dict
        Keys: "series" (list of series dicts), "issues" (list of issue dicts).

    Returns
    -------
    str
        A human-readable recommendation describing the most useful next step.
    """
    series = data.get("series", [])
    issues = data.get("issues", [])

    if not series and not issues:
        return "Start by adding your first comic series, then its issues."

    series_titles = {s["title"] for s in series}
    issue_titles = {i["title"] for i in issues}

    incomplete_series = [s["title"] for s in series if not any(
        i["title"] == s["title"] for i in issues
    )]

    if incomplete_series:
        return (
            f"Complete your collection: {len(incomplete_series)} series have no issues "
            f"yet. Try adding issues for: {', '.join(incomplete_series[:3])}."
        )

    active_titles = find_most_active_issues(issues)
    if active_titles:
        top = active_titles[0]
        return (
            f"Keep going! '{top}' is your most active series. "
            f"Consider adding the next issue or browsing related titles."
        )

    return "You have a solid start. Add more issues to see detailed recommendations."
