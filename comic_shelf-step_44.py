# === Stage 44: Разбор чисел и дат ===
# Project: ComicShelf
from datetime import date


class ParseError(ValueError):
    """Raised when a string cannot be parsed into the requested type."""


def parse_int(text, *, default=None, base=10):
    """Parse an integer from a string, returning *default* on failure."""
    if text is None:
        return default
    text = text.strip()
    if not text:
        return default
    try:
        return int(text, base)
    except ValueError as exc:
        raise ParseError(f"invalid integer literal: {text!r}") from exc


def parse_number(text):
    """Parse an integer or float from a string, raising ParseError on failure."""
    if text is None:
        raise ParseError("no input to parse")
    text = text.strip()
    if not text:
        raise ParseError("empty input to parse")
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError as exc:
        raise ParseError(f"invalid number literal: {text!r}") from exc


def parse_date(text, *, fmt="%Y-%m-%d"):
    """Parse a date string using *fmt*, returning a datetime.date or None."""
    if text is None:
        return None
    text = text.strip()
    if not text:
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None
