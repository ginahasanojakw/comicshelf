# === Stage 19: Недельный отчёт ===
# Project: ComicShelf
from collections import Counter


def weekly_report(issues):
    """Return a weekly report text summarizing issues by publication and status.

    The report lists each publication, the number of issues released that week,
    the total number of issues, and the breakdown of issue statuses.
    """
    by_publication = Counter()
    status_counts = Counter()
    for issue in issues:
        by_publication[issue["publisher"]] += 1
        status_counts[issue["status"]] += 1

    lines = ["Weekly Comic Report", "==================", ""]

    lines.append("{:<20} {:>10} {:>10} {:>10}".format(
        "Publication", "This Week", "Total", "Status Breakdown"))

    for publication in sorted(by_publication):
        count = by_publication[publication]
        breakdown = ", ".join(
            "{}: {}".format(status, status_counts[status])
            for status in sorted(status_counts)
        )
        lines.append("{:<20} {:>10} {:>10} {}".format(
            publication, count, count, breakdown))

    lines.append("")
    lines.append("Total publications: {}".format(len(by_publication)))
    lines.append("Total issues: {}".format(sum(by_publication.values())))
    return "\n".join(lines)
