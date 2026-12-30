# === Stage 65: Версия и список изменений ===
# Project: ComicShelf
"""ComicShelf project changelog and version metadata module."""

VERSION = "1.0.0"

PROJECT_NAME = "ComicShelf"
PROJECT_DESCRIPTION = "A collection of comics: series, issues, status, and gaps."

CHANGELOG = [
    {
        "version": "1.0.0",
        "date": "2025-01-01",
        "changes": [
            "Introduced the initial data model: 'issue' and 'series' entities.",
            "Issue fields: title, number, publisher, status.",
            "Series field: list of issues.",
            "Added status enumeration for comic issues.",
        ],
    },
    {
        "version": "1.1.0",
        "date": "2025-02-01",
        "changes": [
            "Added gap tracking between consecutive issues in a series.",
            "Implemented helper methods to detect missing issue numbers.",
        ],
    },
    {
        "version": "1.2.0",
        "date": "2025-03-01",
        "changes": [
            "Refactored project into small, self-contained standard-library modules.",
            "Added changelog module with version constant and history data structure.",
        ],
    },
]


def print_version() -> None:
    """Print the current project version."""
    print(f"{PROJECT_NAME} version {VERSION}")


def print_changelog() -> None:
    """Print the project changelog for all recorded versions."""
    for entry in CHANGELOG:
        version = entry["version"]
        date = entry.get("date", "n/a")
        changes = entry.get("changes", [])
        print(f"Version {version} ({date}):")
        for change in changes:
            print(f"  - {change}")
        print()


def get_change_for_version(version: str):
    """Return the changelog entry for the given version string."""
    for entry in CHANGELOG:
        if entry["version"] == version:
            return entry
    return None


def main() -> None:
    print_version()
    print(changelog_label())
    print_changelog()


def changelog_label() -> str:
    """Return a short label describing the changelog section."""
    return f"Project {PROJECT_NAME} changelog"


if __name__ == "__main__":
    main()
