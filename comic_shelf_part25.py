# === Stage 25: Текстовая гистограмма ===
# Project: ComicShelf
"""Distribution histogram for the publisher field of comic issues.

This module provides a self-contained function that renders a text histogram
of publisher values using block characters. It relies only on the standard
library and has no dependencies on other project modules.
"""

from collections import Counter

_BLOCK = "="
_EMPTY = " "
_LINE_WIDTH = 30


def count_publishers(issues):
    """Return a Counter mapping each publisher to its number of issues."""
    publishers = [issue["publisher"] for issue in issues if issue.get("publisher")]
    return Counter(publishers)


def histogram(publishers, top=10):
    """Render a block-character histogram of the top publisher values.

    Parameters
    ----------
    publishers : iterable of str
        Publisher names to be counted.
    top : int
        Maximum number of distinct publishers to display.

    Returns
    -------
    str
        A text histogram where each row corresponds to a publisher and the
        number of blocks is proportional to its frequency.
    """
    counts = Counter(publishers)
    if not counts:
        return "No publisher data available."

    ordered = counts.most_common(top)
    max_count = max(counts.values())
    scale = _LINE_WIDTH / max_count if max_count else 1

    lines = []
    for name, count in ordered:
        blocks = int(count * scale)
        label = f"{name}({count})"
        lines.append(f"{label:<{len(label):>6}} {_EMPTY * (len(label))} {blocks} {_BLOCK * blocks}")
    return "\n".join(lines)


def print_publisher_histogram(issues, top=10):
    """Print the publisher distribution histogram for the given issues."""
    counts = count_publishers(issues)
    print("Publisher distribution:")
    print(histogram(counts, top=top))
    print()
