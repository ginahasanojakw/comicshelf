# === Stage 31: Экспорт в CSV ===
# Project: ComicShelf
import csv
import io


def issue_to_row(issue):
    return [
        issue.title,
        str(issue.number),
        issue.publisher,
        issue.condition,
    ]


def export_issues_to_csv_line(issues):
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["title", "number", "publisher", "condition"])
    for issue in issues:
        writer.writerow(issue_to_row(issue))
    return buffer.getvalue()


def export_series_to_csv_line(series):
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["name", "publisher"])
    for series_entry in series:
        writer.writerow([series_entry.name, series_entry.publisher])
    return buffer.getvalue()


def export_gaps_to_csv_line(gaps):
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["series", "issue_number", "gap_size"])
    for gap in gaps:
        writer.writerow([gap.series, gap.issue_number, gap.size])
    return buffer.getvalue()
