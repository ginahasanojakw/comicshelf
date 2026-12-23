# === Stage 54: Ближайшая неделя ===
# Project: ComicShelf
from datetime import date, timedelta
from collections import defaultdict


def build_weekly_schedule(issues_by_series, series_id, today=None):
    """Return a schedule of upcoming issues for a series over the next 7 days.

    Args:
        issues_by_series (dict): mapping of series id to a list of issue dicts.
        series_id (str): the series id to look up issues for.
        today (date): reference date (defaults to the current date).

    Returns:
        dict: mapping of date (YYYY-MM-DD) to a sorted list of upcoming issues.
              Issues already released on or before ``today`` are skipped.
    """
    if today is None:
        today = date.today()

    window_end = today + timedelta(days=6)
    issues = issues_by_series.get(series_id, [])
    upcoming = []
    for issue in issues:
        release = _parse_release_date(issue)
        if release is None:
            continue
        if today <= release <= window_end:
            upcoming.append((release, issue))

    upcoming.sort(key=lambda pair: pair[0])
    schedule = defaultdict(list)
    for release, issue in upcoming:
        schedule[release.isoformat()].append(issue)
    return dict(schedule)


def _parse_release_date(issue):
    """Best-effort extraction of a release date from an issue dict.

    Tries common keys in order: 'release_date' (date or ISO string),
    'date' (ISO string), 'on_sale_date' (ISO string). Returns None if none
    can be parsed.
    """
    for key in ("release_date", "date", "on_sale_date"):
        value = issue.get(key)
        if value is None:
            continue
        if isinstance(value, date):
            return value
        if isinstance(value, str):
            return _parse_iso(value)
    return None


def _parse_iso(text):
    """Parse an ISO-8601 date string into a date.

    Accepts formats like 'YYYY-MM-DD'. Returns None if parsing fails.
    """
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M"):
        try:
            return date.fromisoformat(text.strip()[:len(fmt)])
        except (ValueError, TypeError):
            continue
    return None
