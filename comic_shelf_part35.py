# === Stage 35: Отчёт в Markdown ===
# Project: ComicShelf
def render_markdown_report(issues):
    """Render a Markdown report of comic issues as a table."""
    if not issues:
        return "# ComicShelf Report\n\nNo issues found.\n"

    headers = ["Title", "Issue #", "Publisher", "Status"]
    rows = [headers]

    for issue in issues:
        rows.append([
            issue["title"],
            issue["issue_number"],
            issue["publisher"],
            issue["status"],
        ])

    lines = []
    lines.append("# ComicShelf Report")
    lines.append("")
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("| " + " | ".join(["---"] * len(headers)) + " |")

    for row in rows[1:]:
        lines.append("| " + " | ".join(str(cell) for cell in row) + " |")

    return "\n".join(lines) + "\n"


def export_markdown_report(issues, path):
    """Export a Markdown report of comic issues to a file."""
    report = render_markdown_report(issues)
    with open(path, "w", encoding="utf-8") as file:
        file.write(report)
    return report


def build_markdown_report(issues):
    """Build a Markdown report string from a list of issue dicts."""
    lines = ["# ComicShelf Report", ""]
    lines.append("| Title | Issue # | Publisher | Status |")
    lines.append("| --- | --- | --- | --- |")

    for issue in issues:
        lines.append(
            f"| {issue['title']} | {issue['issue_number']} "
            f"| {issue['publisher']} | {issue['status']} |"
        )

    return "\n".join(lines) + "\n"


def summarize_gaps(issues):
    """Summarize missing issues within each series."""
    series = {}

    for issue in issues:
        series.setdefault(issue["series"], []).append(issue["issue_number"])

    summary = []
    for name, numbers in series.items():
        numbers = sorted(set(int(n) for n in numbers))
        gaps = [
            n
            for n in range(numbers[0], numbers[-1] + 1)
            if n not in numbers
        ]
        summary.append((name, numbers[0], numbers[-1], len(gaps)))

    return summary
