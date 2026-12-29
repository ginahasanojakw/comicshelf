# === Stage 64: Самопроверка ===
# Project: ComicShelf
import os
import json
from datetime import datetime

COMIC = "Comic"
SERIES = "Series"
ISSUE = "Issue"
PUBLISHER = "Publisher"
STATUS = "Status"
MISSING = "Missing"


class Comic:
    def __init__(self, title, number, publisher, status):
        self.title = title
        self.number = number
        self.publisher = publisher
        self.status = status

    def to_dict(self):
        return {
            "title": self.title,
            "number": self.number,
            "publisher": self.publisher,
            "status": self.status,
        }

    def __str__(self):
        return f"{self.publisher} {self.number}: {self.title} [{self.status}]"


class Series:
    def __init__(self, name, issues=None):
        self.name = name
        self.issues = issues or []

    def add_issue(self, issue):
        self.issues.append(issue)

    def get_issue(self, title, number):
        for issue in self.issues:
            if issue.title == title and issue.number == number:
                return issue
        return None

    def find_missing(self):
        missing = []
        for issue in self.issues:
            if issue.status == MISSING:
                missing.append(issue)
        return missing

    def to_dict(self):
        return {
            "name": self.name,
            "issues": [issue.to_dict() for issue in self.issues],
        }

    def __str__(self):
        return f"{self.name} ({len(self.issues)} issues)"


def create_sample_collection():
    series = Series("Adventure Squad")
    series.add_issue(Comic("The Beginning", 1, "ACME", "read"))
    series.add_issue(Comic("Into the Wild", 2, "ACME", "read"))
    series.add_issue(Comic("Storm Warning", 3, "ACME", MISSING))
    series.add_issue(Comic("Final Battle", 4, "ACME", "read"))

    series2 = Series("Mystery Files")
    series2.add_issue(Comic("Cold Case", 1, "GHOST", "read"))
    series2.add_issue(Comic("The Haunting", 2, "GHOST", MISSING))

    return [series, series2]


def check_collection(collection):
    total_issues = 0
    read_issues = 0
    missing_issues = 0
    print(f"=== Collection Report ({datetime.now().date()}) ===")
    for series in collection:
        print(f"\n{series.name}")
        for issue in series.issues:
            total_issues += 1
            if issue.status == "read":
                read_issues += 1
            elif issue.status == MISSING:
                missing_issues += 1
                print(f"  MISSING: {issue}")
        print(f"  -> {len(series.issues)} issues")
    print(f"\nTotal issues: {total_issues}")
    print(f"Read: {read_issues}")
    print(f"Missing: {missing_issues}")


def save_collection(collection, filename):
    data = [series.to_dict() for series in collection]
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def load_collection(filename):
    if not os.path.exists(filename):
        return create_sample_collection()
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    collection = []
    for series_data in data:
        series = Series(series_data["name"])
        for issue_data in series_data["issues"]:
            issue = Comic(
                issue_data["title"],
                issue_data["number"],
                issue_data["publisher"],
                issue_data["status"],
            )
            series.add_issue(issue)
        collection.append(series)
    return collection


def main():
    filename = "comicshelf.json"
    collection = load_collection(filename)
    check_collection(collection)
    save_collection(collection, filename)


if __name__ == "__main__":
    main()
