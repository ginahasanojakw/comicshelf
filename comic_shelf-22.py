# === Stage 22: Пропущенные номера ===
# Project: ComicShelf
"""Stage 22 of ComicShelf: detect missing issue numbers within a series.

A series is described by its ordered list of known issues. Given the
full range of issue numbers that should exist (from the lowest to the
highest inclusive), this module finds every number in that range that is
not present among the known issues.
"""


def find_missing_issues(known_numbers, full_range=(1, 1)):
    """Return the sorted list of missing issue numbers.

    Parameters
    ----------
    known_numbers : iterable[int]
        The issue numbers that are known to exist in the series.
    full_range : tuple[int, int] | None
        The inclusive (start, stop) range of issue numbers to inspect.
        Defaults to (1, 1) meaning only number 1.

    Returns
    -------
    list[int]
        Every integer in ``full_range`` that does not appear in
        ``known_numbers``, sorted in ascending order.
    """
    if full_range is None:
        full_range = (1, 1)
    start, stop = full_range
    known = set(known_numbers)
    missing = [number for number in range(start, stop + 1) if number not in known]
    return sorted(missing)


def detect_gaps(series_issues):
    """Detect missing issue numbers for a single series.

    Parameters
    ----------
    series_issues : sequence[Issue]
        The issues belonging to one series. Each issue must expose an
        attribute ``number`` holding its issue number.

    Returns
    -------
    list[int]
        The sorted list of missing issue numbers for the series.
    """
    numbers = [issue.number for issue in series_issues]
    full_range = (min(numbers), max(numbers)) if numbers else (1, 1)
    return find_missing_issues(numbers, full_range)


if __name__ == "__main__":
    sample = [1, 2, 3, 5, 6, 8, 9, 10]
    print("Missing numbers:", find_missing_issues(sample))
