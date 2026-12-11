# === Stage 36: HTML-отчёт ===
# Project: ComicShelf
import html
import datetime


def escape(value):
    if value is None:
        return ""
    return html.escape(str(value))


def render_issues(issues):
    lines = []
    lines.append("<!DOCTYPE html>")
    lines.append("<html lang='en'>")
    lines.append("<head>")
    lines.append("<meta charset='utf-8'>")
    lines.append("<title>ComicShelf Report</title>")
    lines.append("</head>")
    lines.append("<body>")
    lines.append("<h1>ComicShelf Report</h1>")
    lines.append("<p>Generated: " + escape(datetime.datetime.now().isoformat()) + "</p>")
    lines.append("<h2>Issues</h2>")
    lines.append("<table border='1' cellpadding='5'>")
    lines.append("<tr><th>Title</th><th>Number</th><th>Publisher</th><th>Status</th></tr>")
    for issue in issues:
        title = escape(issue.title)
        number = escape(issue.number)
        publisher = escape(issue.publisher)
        status = escape(issue.status)
        rows = "<tr><td>" + title + "</td><td>" + number + "</td>"
        rows += "<td>" + publisher + "</td><td>" + status + "</td></tr>"
        lines.append(rows)
    lines.append("</table>")
    lines.append("</body>")
    lines.append("</html>")
    return "\n".join(lines)


def render_series(series):
    lines = []
    lines.append("<h2>Series</h2>")
    lines.append("<table border='1' cellpadding='5'>")
    lines.append("<tr><th>Title</th><th>Issues</th><th>Missing</th></tr>")
    for series in series:
        title = escape(series.title)
        issue_count = escape(len(series.issues))
        missing_count = escape(len(series.missing_issues))
        rows = "<tr><td>" + title + "</td><td>" + issue_count + "</td>"
        rows += "<td>" + missing_count + "</td></tr>"
        lines.append(rows)
    lines.append("</table>")
    return "\n".join(lines)
