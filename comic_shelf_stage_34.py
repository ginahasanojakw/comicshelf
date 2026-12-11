# === Stage 34: Миграции схемы ===
# Project: ComicShelf
import copy
from typing import Callable, Dict, List, Tuple


MigrationFunction = Callable[[Dict[str, List[dict]]], Dict[str, List[dict]]]


def run_migration_chain(data: Dict[str, List[dict]],
                        chain: List[MigrationFunction]) -> Dict[str, List[dict]]:
    current = copy.deepcopy(data)
    for migration in chain:
        current = migration(current)
    return current


def migrate_publishers_to_abbreviations(data: Dict[str, List[dict]]) -> Dict[str, List[dict]]:
    current = copy.deepcopy(data)
    current.setdefault("publishers", [])
    mapping = {
        "Marvel Comics": "MARVEL",
        "DC Comics": "DC",
        "Image Comics": "IMAGE",
    }
    for issue in current.setdefault("issues", []):
        publisher = issue.get("publisher")
        if publisher in mapping:
            issue["publisher_abbrev"] = mapping[publisher]
    return current


def migrate_issue_status_field(data: Dict[str, List[dict]]) -> Dict[str, List[dict]]:
    current = copy.deepcopy(data)
    status_map = {
        "read": "READ",
        "want": "WANT",
        "plan": "PLAN",
        "dropped": "DROPPED",
        "on_hold": "ON_HOLD",
    }
    for issue in current.setdefault("issues", []):
        raw = issue.get("status")
        if raw in status_map:
            issue["status_code"] = status_map[raw]
    return current


def migrate_fill_gaps(data: Dict[str, List[dict]]) -> Dict[str, List[dict]]:
    current = copy.deepcopy(data)
    for series in current.setdefault("series", []):
        max_number = max((int(v.get("number", 0)) for v in series.get("issues", [])), default=0)
        for missing in range(1, max_number + 1):
            current.setdefault("missing_issues", []).append({
                "series_id": series["series_id"],
                "series_name": series.get("name"),
                "issue_number": missing,
                "issue_title": None,
                "issue_publisher": None,
                "status": "MISSING",
                "status_code": "MISSING",
            })
    return current


def run_full_migration(data: Dict[str, List[dict]]) -> Dict[str, List[dict]]:
    chain: List[MigrationFunction] = [
        migrate_publishers_to_abbreviations,
        migrate_issue_status_field,
        migrate_fill_gaps,
    ]
    return run_migration_chain(data, chain)
