# === Stage 55: Тесты граничных случаев ===
# Project: ComicShelf
import calendar
import datetime


def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def parse_publication_date(raw):
    if raw is None:
        return None
    text = raw.strip()
    if not text:
        return None
    formats = [
        "%Y-%m-%d",
        "%Y/%m/%d",
        "%B %d, %Y",
        "%d %B %Y",
        "%Y.%m.%d",
        "%m/%d/%Y",
        "%d/%m/%Y",
    ]
    for fmt in formats:
        try:
            parsed = datetime.datetime.strptime(text, fmt)
            return parsed.date()
        except ValueError:
            continue
    return None


def normalize_date(year, month, day):
    if year is None or month is None or day is None:
        return None
    year = int(year.strip())
    month = int(month.strip())
    day = int(day.strip())
    try:
        return datetime.date(year, month, day)
    except ValueError:
        return None


def clamp_month(month):
    return max(1, min(12, month))


def clamp_day(month, day):
    if not is_leap_year(month):
        return max(1, min(28, day))
    return max(1, min(30, day))


def validate_issue_date(month, day):
    if month is None or day is None:
        return None
    month = clamp_month(month)
    day = clamp_day(month, day)
    return datetime.date(2000, month, day)


def count_skipped(first, last):
    if first is None or last is None:
        return 0
    return max(0, last - first + 1)


def parse_range(raw):
    if raw is None:
        return None, None
    text = raw.strip()
    if not text:
        return None, None
    parts = text.split(",")
    first = parse_publication_date(parts[0])
    last = parse_publication_date(parts[1]) if len(parts) > 1 else None
    return first, last


def describe_series(title, number, publisher, status):
    if title is None:
        title = ""
    if number is None:
        number = "?"
    if publisher is None:
        publisher = "Unknown"
    if status is None:
        status = "Unknown"
    return f"{title} #{number} ({publisher}) - {status}"


def is_blank(value):
    return value is None or value.strip() == ""


def safe_int(value):
    if value is None:
        return 0
    try:
        return int(str(value).strip())
    except (ValueError, TypeError):
        return 0


def summarize_publication(months, days):
    if is_blank(months):
        months = 0
    if is_blank(days):
        days = 0
    return max(0, int(safe_int(months)), max(0, int(safe_int(days))))
