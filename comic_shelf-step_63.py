# === Stage 63: Демонстрационный сценарий ===
# Project: ComicShelf
"""demo module for ComicShelf: shows a main scenario with issue and series."""


def demo():
    """Run through the main scenario using Issue and Series."""
    from models import Issue, Series

    series = Series(title="Sandman", publisher="DC Comics")

    print("Series:", series)
    print("Added issue #1:", series.add_issue(Issue("Dream of the Fell", 1, series.publisher)))
    print("Added issue #2:", series.add_issue(Issue("A Game of You", 2, series.publisher)))
    print("Added issue #3:", series.add_issue(Issue("The Sound of Their Wings", 3, series.publisher)))

    print("Count:", series.count)
    print("Issues:", series.issues)
    print("Has issue #2:", series.has_issue(2))
    print("Has missing issue #4:", series.has_issue(4))

    print("Missing issues:", series.missing_issues(1, 6))

    issue = series.issues[1]
    print("Issue #1:", issue)
    print("Issue #1 title:", issue.title)
    print("Issue #1 number:", issue.number)
    print("Issue #1 publisher:", issue.publisher)

    print("Series issues:", series.list_issues())
    print("Series issues with numbers:", series.list_issues_with_numbers())
    print("Series title:", series.title)
    print("Series publisher:", series.publisher)


if __name__ == "__main__":
    demo()
