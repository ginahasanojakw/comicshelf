# === Stage 21: Скользящее среднее ===
# Project: ComicShelf
"""
comic_shelf.rolling_mean.py

Standalone module for computing a moving average over a numeric signal
associated with comic book issues.

This module is self-contained and depends only on the Python standard
library. It does not import anything from the rest of the project.
"""

from collections import deque


def moving_average(values, window):
    """
    Compute the moving average of a numeric sequence.

    Args:
        values: An iterable of numbers.
        window: A positive integer indicating the number of recent values
                to average for each output point.

    Returns:
        A list of floats, one for each valid trailing window of ``values``.

    Raises:
        ValueError: If ``window`` is not a positive integer.
        TypeError: If any element of ``values`` is not a number.
    """
    if not isinstance(window, int) or isinstance(window, bool) or window <= 0:
        raise ValueError("window must be a positive integer")

    total = 0.0
    sum_window = deque(maxlen=window)

    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("values must be numeric")
        total += value
        sum_window.append(value)
        if len(sum_window) == window:
            yield total / window


def moving_average_list(values, window):
    """
    Compute the moving average as a plain list (convenience wrapper).

    Args:
        values: An iterable of numbers.
        window: A positive integer window size.

    Returns:
        A list of floats.
    """
    return list(moving_average(values, window))


def rolling_issue_rating(issues, rating_key, window):
    """
    Compute a moving average of a per-issue numeric rating.

    Args:
        issues: An iterable of issue-like objects, each exposing ``rating_key``.
        rating_key: The attribute name holding the numeric rating.
        window: A positive integer window size.

    Returns:
        A list of floats, one per trailing window of issues.
    """
    ratings = [getattr(issue, rating_key) for issue in issues]
    return moving_average_list(ratings, window)
