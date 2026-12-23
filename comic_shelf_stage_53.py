# === Stage 53: Повторяющиеся напоминания ===
# Project: ComicShelf
import calendar
from datetime import date, timedelta


def next_occurrence(today: date, frequency: str, start: date) -> date | None:
    """Return the next reminder date strictly after today.

    `frequency` is one of "daily", "weekly" or "monthly".
    `start` is the reference date the schedule is based on.
    Returns None when no future occurrence exists (year/month overflow).
    """
    if frequency == "daily":
        return today + timedelta(days=1)

    if frequency == "weekly":
        delta = (start - today).days + 7
        return today + timedelta(days=delta)

    if frequency == "monthly":
        month = start.month
        year = start.year
        while True:
            candidate = _build_month_date(year, month, start)
            if candidate is not None and candidate > today:
                return candidate
            if month == 12:
                month = 1
                year += 1
            else:
                month += 1

    raise ValueError(f"Unknown frequency: {frequency!r}")


def _build_month_date(year: int, month: int, start: date) -> date | None:
    """Build a date for the given month using the start date as the template.

    The day component is clamped to the last valid day of the target month,
    which handles month-length changes and leap years correctly.
    """
    if month < 1 or month > 12:
        return None

    day = start.day
    last_day = calendar.monthrange(year, month)[1]
    if day > last_day:
        day = last_day

    return date(year, month, day)


def days_until(today: date, frequency: str, start: date) -> int | None:
    """Return how many days until the next reminder, or None."""
    next_date = next_occurrence(today, frequency, start)
    if next_date is None:
        return None
    return (next_date - today).days
