# === Stage 48: Подсказки команд ===
# Project: ComicShelf
"""difflib-based fuzzy command lookup for ComicShelf CLI."""

import difflib
from typing import List

SUGGESTIONS_CACHE: "dict[str, List[str]]" = {}


def get_command_suggestions(query: str, candidates: List[str],
                          limit: int = 3) -> List[str]:
    """Return up to `limit` likely-correct command names for `query`.

    Uses difflib to find the closest matches; returns an empty list when
    nothing is close enough to suggest.
    """
    if not query:
        return []
    if not candidates:
        return []

    query = query.strip().lower()
    if not query:
        return []

    best = difflib.get_close_matches(query, candidates, n=limit, cutoff=0.6)
    if best:
        return best
    return []


def suggest_commands(query: str, limit: int = 3) -> List[str]:
    """Return fuzzy command suggestions, memoized by query string."""
    if not query:
        return []
    cache_key = query.strip().lower()
    if cache_key in SUGGESTIONS_CACHE:
        return SUGGESTIONS_CACHE[cache_key]

    candidates = list(COMMANDS.keys())
    result = get_command_suggestions(cache_key, candidates, limit=limit)

    SUGGESTIONS_CACHE[cache_key] = result
    return result


COMMANDS: "dict[str, str]" = {
    "add": "Add a new comic series",
    "remove": "Remove a comic series",
    "update": "Update comic series details",
    "list": "List all comic series",
    "show": "Show details of a comic series",
    "add_issue": "Add an issue to a series",
    "remove_issue": "Remove an issue from a series",
    "list_issues": "List issues of a series",
    "add_gap": "Mark a gap between issues",
    "remove_gap": "Remove a gap",
    "list_gaps": "List all gaps",
    "set_state": "Change the state of an issue",
    "list_states": "List known issue states",
    "export": "Export the collection to a file",
    "import": "Import a collection from a file",
    "help": "Show help and available commands",
}
