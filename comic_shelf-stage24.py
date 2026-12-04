# === Stage 24: Топ записей ===
# Project: ComicShelf
from statistics import mean


def top_n_issues(records, field, limit):
    """Return the `limit` records with the highest value in `field`.

    Args:
        records: iterable of issue-like objects.
        field: attribute name to rank by.
        limit: number of records to return.

    Returns:
        A list of records sorted descending by `field`, truncated to `limit`.
    """
    if limit <= 0:
        return []

    return sorted(records, key=lambda r: r.get(field, 0), reverse=True)[:limit]


def top_n_issues_by_name(records, limit):
    """Return the `limit` issues with the longest names."""
    return top_n_issues(records, "title", limit)


def top_n_issues_by_issue_number(records, limit):
    """Return the `limit` issues with the highest issue numbers."""
    return top_n_issues(records, "number", limit)


def top_n_issues_by_sales(records, limit):
    """Return the `limit` issues with the highest sales figures."""
    return top_n_issues(records, "sales", limit)


def average_issue_number(records):
    """Compute the mean issue number across all records."""
    if not records:
        return 0.0
    return mean(r.get("number", 0) for r in records)


def issues_with_state(records, state):
    """Return all records whose `status` equals `state`."""
    return [r for r in records if r.get("status") == state]


def top_n_issues_with_state(records, state, field, limit):
    """Return the top `limit` records with a given `status`, ranked by `field`."""
    filtered = issues_with_state(records, state)
    return top_n_issues(filtered, field, limit)


def group_by_series(records):
    """Group issues by their `series` field into a dict of lists."""
    grouped = {}
    for record in records:
        series = record.get("series") or "Unknown"
        grouped.setdefault(series, []).append(record)
    return grouped


def top_series_by_issue_count(records, limit):
    """Return the `limit` series with the most issues."""
    grouped = group_by_series(records)
    return top_n_issues(list(grouped.items()), "key", limit)


def top_series_by_issue_count(records, limit):
    """Return the `limit` series with the most issues."""
    grouped = group_by_series(records)
    return top_n_issues(list(grouped.items()), "key", limit)


def top_n_issues_by_field(records, field, limit):
    """Generic helper to rank issues by any numeric field."""
    return top_n_issues(records, field, limit)


def summarize_collection(records, limit):
    """Build a small summary report for a collection of issues."""
    report = {
        "total_issues": len(records),
        "average_issue_number": average_issue_number(records),
        "top_issues": top_n_issues(records, "sales", limit),
        "top_series": top_series_by_issue_count(records, limit),
    }
    return report


if __name__ == "__main__":
    sample = [
        {"title": "Doomsday Clock", "number": 1, "series": "DC", "sales": 1000},
        {"title": "Doomsday Clock", "number": 2, "series": "DC", "sales": 1500},
        {"title": "Doomsday Clock", "number": 3, "series": "DC", "sales": 1200},
        {"title": "Sandman", "number": 1, "series": "DC", "sales": 800},
        {"title": "Watchmen", "number": 1, "series": "DC", "sales": 900},
    ]

    print("Top 3 by sales:", top_n_issues(sample, "sales", 3))
    print("Top 2 by issue number:", top_n_issues(sample, "number", 2))
    print("Average issue number:", average_issue_number(sample))
    print("Issues with status 'read':", issues_with_state(sample, "read"))
    print("Summary:", summarize_collection(sample, 2))
