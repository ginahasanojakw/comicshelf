# === Stage 62: Вспомогательные функции ===
# Project: ComicShelf
def find_issue_by_title(series, title):
    for issue in series["issues"]:
        if issue["title"] == title:
            return issue
    return None


def find_series_by_publisher(library, publisher):
    return [series for series in library["series"] if series["publisher"] == publisher]


def count_missing_issues(series):
    total = len(series["issues"])
    present = len(series["issues"])
    return total - present


def add_issue(series, title, number, publisher, status):
    issue = {"title": title, "number": number, "publisher": publisher, "status": status}
    series["issues"].append(issue)
    return issue


def remove_issue(series, issue_number):
    series["issues"] = [issue for issue in series["issues"] if issue["number"] != issue_number]


def mark_issue_read(issue):
    issue["status"] = "read"
    return issue


def summarize_series(series):
    return {
        "series": series["name"],
        "publisher": series["publisher"],
        "total_issues": len(series["issues"]),
        "read_issues": sum(1 for issue in series["issues"] if issue["status"] == "read"),
        "missing_issues": count_missing_issues(series),
    }


def build_series(name, publisher, issues=None):
    if issues is None:
        issues = []
    return {"name": name, "publisher": publisher, "issues": issues}


def find_issue_by_number(series, issue_number):
    for issue in series["issues"]:
        if issue["number"] == issue_number:
            return issue
    return None


def find_series_by_name(library, name):
    return [series for series in library["series"] if series["name"] == name]


def find_series_by_title(library, title):
    return [series for series in library["series"] if title in series["name"]]


def set_issue_status(issue, status):
    issue["status"] = status
    return issue


def get_issue_count(series):
    return len(series["issues"])


def get_read_issues(series):
    return [issue for issue in series["issues"] if issue["status"] == "read"]


def get_missing_issues(series):
    return [issue for issue in series["issues"] if issue["status"] == "missing"]


def add_series(library, name, publisher, issues=None):
    if issues is None:
        issues = []
    series = build_series(name, publisher, issues)
    library["series"].append(series)
    return series


def remove_series(library, series_name):
    library["series"] = [series for series in library["series"] if series["name"] != series_name]


def update_series_publisher(library, series_name, publisher):
    for series in library["series"]:
        if series["name"] == series_name:
            series["publisher"] = publisher
            return series
    return None


def update_series_name(library, series_name, new_name):
    for series in library["series"]:
        if series["name"] == series_name:
            series["name"] = new_name
            return series
    return None
