# === Stage 23: Аномальные значения ===
# Project: ComicShelf
import math


def mean(values):
    if not values:
        return 0.0
    return sum(values) / len(values)


def standard_deviation(values):
    if len(values) < 2:
        return 0.0
    m = mean(values)
    variance = sum((v - m) ** 2 for v in values) / (len(values) - 1)
    return math.sqrt(variance)


def detect_anomaly(issue_number, series_issues):
    """
    Identify an anomalous issue number using a simple statistical method.

    An issue number is considered anomalous when it deviates from the
    central tendency of the other issues in the same series by more than
    two standard deviations.  When the series is too small to compute a
    reliable spread, the deviation is judged against the interquartile
    range instead.

    Returns True when issue_number is an anomaly, False otherwise.
    """
    others = [i for i in series_issues if i != issue_number]
    if not others:
        return False

    deviation = abs(issue_number - mean(others))

    if len(others) >= 4:
        threshold = 2 * standard_deviation(others)
    else:
        sorted_issues = sorted(others)
        q1 = _percentile(sorted_issues, 25)
        q3 = _percentile(sorted_issues, 75)
        iqr = q3 - q1
        threshold = 1.5 * iqr if iqr > 0 else 0

    return threshold > 0 and deviation > threshold


def _percentile(sorted_values, percent):
    if not sorted_values:
        return 0.0
    rank = (percent / 100.0) * (len(sorted_values) - 1)
    lower = int(math.floor(rank))
    upper = int(math.ceil(rank))
    if lower == upper:
        return sorted_values[lower]
    weight = rank - lower
    return sorted_values[lower] * (1 - weight) + sorted_values[upper] * weight


if __name__ == "__main__":
    series_issues = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 25]
    print(detect_anomaly(25, series_issues))  # True
    print(detect_anomaly(6, series_issues))    # False
