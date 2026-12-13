# === Stage 38: Карточка записи ===
# Project: ComicShelf
def render_issue_card(issue: dict, series: dict | None = None) -> str:
    """Return a compact one-issue card with its series nested inside."""
    lines = [f"#{issue['number']} {issue['title']}"]
    lines.append(f"  by {issue['publisher']}")
    lines.append(f"  Status: {issue['state']}")
    if series is not None:
        lines.append(f"  Series: {series['title']}")
        lines.append(f"    {series['issues']} issues")
    return "\n".join(lines)


def format_issue_card(issue: dict, series: dict | None = None) -> str:
    """Format a single issue record into a compact card string."""
    return render_issue_card(issue, series)


def card_from_record(record: dict) -> str:
    """Build an issue card from a flat record dict.

    Accepts either a nested structure (with a 'series' key) or a flat
    one where series fields are prefixed with 'series_'.
    """
    series = record.get("series")
    if series is None:
        series = {
            "title": record.get("series_title"),
            "issues": record.get("series_issues", "?"),
        }
    return render_issue_card(record, series)


def summarize_card(issue: dict, series: dict | None = None) -> str:
    """Return a terse summary line for a single issue card."""
    return f"{issue['number']}: {issue['title']} [{issue['state']}]"


def build_issue_card(issue: dict, series: dict | None = None) -> str:
    """Alias for render_issue_card, kept for consistency across modules."""
    return render_issue_card(issue, series)


def format_card(issue: dict, series: dict | None = None) -> str:
    """Format a single issue into a compact card string."""
    return render_issue_card(issue, series)


if __name__ == "__main__":
    sample_issue = {
        "title": "The Last Chapter",
        "number": 42,
        "publisher": "Acme Comics",
        "state": "read",
    }
    sample_series = {
        "title": "Endless Odyssey",
        "issues": 42,
    }
    print(render_issue_card(sample_issue, sample_series))
    print()
    print(render_issue_card(sample_issue))
