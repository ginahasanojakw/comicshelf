# === Stage 50: Алиасы команд ===
# Project: ComicShelf
from collections import namedtuple
from typing import Dict, List, Optional, Set

ShelfCommand = namedtuple(
    "ShelfCommand",
    ["name", "aliases", "description", "arg_count", "accepts", "action"],
)

CommandAliases = {
    "add": "add_issue",
    "show": "show_issue",
    "list": "list_series",
    "ls": "list_series",
    "status": "show_issue",
    "st": "show_issue",
    "help": "help",
    "h": "help",
}

Shorthand = namedtuple("Shorthand", ["abbr", "expands_to", "max_uses"])

DEFAULT_SHORTHANDS: List[Shorthand] = [
    Shorthand("ss", "series", 5),
    Shorthand("ip", "issue", 20),
    Shorthand("pu", "publisher", 3),
    Shorthand("sk", "skip", 10),
    Shorthand("cv", "collect", 5),
    Shorthand("st", "status", 20),
    Shorthand("bn", "begin", 1),
    Shorthand("en", "end", 1),
    Shorthand("rc", "restore", 10),
    Shorthand("al", "all", 1),
    Shorthand("no", "none", 1),
    Shorthand("y", "yes", 1),
    Shorthand("n", "no", 1),
    Shorthand("t", "today", 1),
    Shorthand("w", "week", 1),
    Shorthand("m", "month", 1),
    Shorthand("y", "year", 1),
    Shorthand("?", "help", 1),
    Shorthand("!", "cancel", 1),
    Shorthand("x", "exit", 1),
]

CommandRegistry = {}


def register_command(
    command: ShelfCommand,
    registry: Optional[Dict[str, ShelfCommand]] = None,
) -> Dict[str, ShelfCommand]:
    """Register a command under its name and every alias."""
    registry = registry if registry is not None else CommandRegistry
    for key in command.name + tuple(command.aliases):
        registry[key] = command
    return registry


def resolve_command_alias(alias: str) -> Optional[ShelfCommand]:
    """Return the canonical command for an alias, or None."""
    return CommandRegistry.get(alias)


def find_shorthand(token: str) -> Optional[Shorthand]:
    """Return the shorthand whose abbreviation matches the token."""
    for shorthand in DEFAULT_SHORTHANDS:
        if token.lower() == shorthand.abbr.lower():
            return shorthand
    return None


def expand_shorthand(token: str, used: Set[str]) -> Optional[str]:
    """
    Expand a shorthand token to its full word.
    A token is treated as a shorthand only when it is not a bareword
    and has not been used as a shorthand before in the same sentence.
    """
    if token in used:
        return None
    if len(token) > 1 and all(c.isalpha() for c in token):
        shorthand = find_shorthand(token)
        if shorthand is not None and shorthand.max_uses > 0:
            used.add(token)
            return shorthand.expands_to
    return None


def parse_input_line(
    raw: str, used: Optional[Set[str]] = None
) -> List[str]:
    """
    Turn a raw input line into a list of tokens.
    Each shorthand is expanded in place before returning.
    """
    tokens = raw.split()
    used = used if used is not None else set()
    result: List[str] = []
    for token in tokens:
        expanded = expand_shorthand(token, used)
        if expanded is not None:
            result.append(expanded)
        else:
            result.append(token)
    return result


def count_shorthands(tokens: List[str]) -> int:
    """Count how many tokens in the list are shorthand abbreviations."""
    total = 0
    used: Set[str] = set()
    for token in tokens:
        if expand_shorthand(token, used) is not None:
            total += 1
    return total


def command_lookup(
    alias: str, registry: Optional[Dict[str, ShelfCommand]] = None
) -> Optional[ShelfCommand]:
    """Look up a command by alias in a given registry."""
    registry = registry if registry is not None else CommandRegistry
    return registry.get(alias)
