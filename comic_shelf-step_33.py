# === Stage 33: Загрузка из файла ===
# Project: ComicShelf
"""Stage 33 module: load comic issue states from an external file.

Provides a robust loader that reads a state file describing which issues
of which series are available, damaged, or missing. Handles both a valid
file and the two error conditions required by the project: a missing file
and a malformed (corrupt) file.
"""

import json
from pathlib import Path


class StateFileError(Exception):
    """Raised when the state file cannot be read or parsed.

    This single exception type distinguishes the two failure modes through
    its message so callers can react appropriately.
    """


def _clean_text(value):
    """Return a stripped string, or an empty string for falsy values."""
    if value is None:
        return ""
    return str(value).strip()


def load_states(path):
    """Load issue states from *path* and return a nested mapping.

    The returned structure maps a series identifier to a mapping of issue
    number to state. The state is one of the canonical strings
    ``"available"``, ``"damaged"`` or ``"missing"``.

    Args:
        path (str | Path): Location of the JSON state file.

    Returns:
        dict: ``{series_id: {issue_number: state}}``

    Raises:
        FileNotFoundError: If *path* does not exist.
        StateFileError: If the file exists but its contents are malformed.
    """
    path = Path(path)

    if not path.is_file():
        raise FileNotFoundError(f"State file not found: {path}")

    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise StateFileError(f"Could not read state file {path}: {exc}")

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise StateFileError(f"State file {path} is corrupt: {exc}")

    if not isinstance(data, dict):
        raise StateFileError(f"State file {path} must contain a JSON object")

    result = {}
    for series_id, issues in data.items():
        series_id = _clean_text(series_id)
        if not series_id:
            continue
        states = {}
        for issue_number, state in issues.items():
            state = _clean_text(state)
            if not state:
                continue
            if state not in ("available", "damaged", "missing"):
                raise StateFileError(
                    f"Unknown state {state!r} for series {series_id!r}, "
                    f"issue {issue_number!r}"
                )
            states[issue_number] = state
        if states:
            result[series_id] = states

    return result
