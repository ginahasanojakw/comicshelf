# === Stage 56: Тесты импорта и экспорта ===
# Project: ComicShelf
import csv
import json
from io import StringIO

from comic_shelf.model import Issue, Series, Status


def load_issues_from_csv(text: str) -> list[Issue]:
    reader = csv.DictReader(StringIO(text))
    issues: list[Issue] = []
    for row in reader:
        issues.append(
            Issue(
                title=row["title"],
                number=int(row["number"]),
                publisher=row["publisher"],
                status=Status(row["status"]),
            )
        )
    return issues


def issues_to_csv_string(issues: list[Issue]) -> str:
    buffer = StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["title", "number", "publisher", "status"])
    for issue in issues:
        writer.writerow(
            [issue.title, issue.number, issue.publisher, issue.status.value]
        )
    return buffer.getvalue()


def load_series_from_json(text: str) -> dict[str, Series]:
    data = json.loads(text)
    series: dict[str, Series] = {}
    for entry in data["series"]:
        series[entry["id"]] = Series(
            name=entry["name"],
            publisher=entry["publisher"],
            issues=load_issues_from_json(entry["issues"]),
        )
    return series


def series_to_json_string(series: dict[str, Series]) -> str:
    buffer = StringIO()
    payload = {
        "series": [
            {
                "id": sid,
                "name": s.name,
                "publisher": s.publisher,
                "issues": [
                    {
                        "title": i.title,
                        "number": i.number,
                        "publisher": i.publisher,
                        "status": i.status.value,
                    }
                    for i in s.issues
                ],
            }
            for sid, s in series.items()
        ]
    }
    json.dump(payload, buffer, indent=2)
    return buffer.getvalue()


def load_series_from_csv(text: str) -> dict[str, Series]:
    reader = csv.DictReader(StringIO(text))
    series: dict[str, Series] = {}
    for row in reader:
        series[row["id"]] = Series(
            name=row["name"],
            publisher=row["publisher"],
            issues=load_issues_from_csv(row["issues"]),
        )
    return series


def series_to_csv_string(series: dict[str, Series]) -> str:
    buffer = StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["id", "name", "publisher", "issues"])
    for sid, s in series.items():
        issue_lines = ",".join(
            f'{i.title},{i.number},{i.publisher},{i.status.value}'
            for i in s.issues
        )
        writer.writerow([sid, s.name, s.publisher, issue_lines])
    return buffer.getvalue()
