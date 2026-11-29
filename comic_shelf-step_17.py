# === Stage 17: История изменений ===
# Project: ComicShelf
from datetime import date


class Change:
    """A single edit applied to an issue during its lifetime."""

    def __init__(self, changed_at, what):
        self.changed_at = changed_at
        self.what = what

    def __repr__(self):
        return f"Change({self.changed_at!r}, {self.what!r})"


def parse_date(text):
    """Turn a 'YYYY-MM-DD' string into a date, or None if invalid."""
    try:
        return date.fromisoformat(text.strip())
    except ValueError:
        return None


class IssueHistory:
    """Holds the change log for a comic issue, stored as a list."""

    def __init__(self):
        self.changes = []

    def add_change(self, changed_at, what):
        """Record a change. Returns True on success, False if the date is invalid."""
        parsed = parse_date(changed_at)
        if parsed is None:
            return False
        self.changes.append(Change(parsed, what))
        return True

    def __len__(self):
        return len(self.changes)

    def __iter__(self):
        return iter(self.changes)

    def latest(self):
        if not self.changes:
            return None
        return self.changes[-1]

    def summary(self):
        if not self.changes:
            return "No changes recorded."
        return ", ".join(f"{c.changed_at}: {c.what}" for c in self.changes)
