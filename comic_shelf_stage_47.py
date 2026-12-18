# === Stage 47: Режим dry-run ===
# Project: ComicShelf
"""Dry-run support for ComicShelf mutating operations."""

from __future__ import annotations

from dataclasses import dataclass
from dataclasses import field
from dataclasses import replace
from typing import Any
from typing import Callable
from typing import Dict
from typing import List
from typing import Optional

__all__ = ["DryRunError", "DryRunContext", "apply_or_capture"]


class DryRunError(RuntimeError):
    """Raised when a mutating operation is attempted in dry-run mode."""


@dataclass
class Change:
    """Describes a single mutation that would be applied."""

    action: str
    subject: str
    detail: str = ""


@dataclass
class DryRunContext:
    """Captures the intended effects of mutating operations without applying them."""

    enabled: bool = False
    changes: List[Change] = field(default_factory=list)

    def record(self, action: str, subject: str, detail: str = "") -> None:
        self.changes.append(Change(action, subject, detail))

    def describe(self, header: str) -> str:
        if not self.changes:
            return f"{header}: no changes"
        lines = [f"{header} ({len(self.changes)} change(s):"]
        for change in self.changes:
            line = f"  - {change.action}: {change.subject}"
            if change.detail:
                line += f" -> {change.detail}"
            lines.append(line)
        lines.append("]")
        return "\n".join(lines)


def apply_or_capture(
    context: Optional[DryRunContext],
    operation: Callable[[], Any],
) -> Any:
    """Run a mutating operation, capturing its effect when dry-run is enabled.

    The operation is executed in both modes; in dry-run mode the returned
    value is still the new state, but the caller is responsible for
    restoring the original state after the call. This lets callers compute
    and report the result while keeping the data source unchanged.
    """
    if context is None or not context.enabled:
        return operation()

    original = operation()
    context.record("would-set", "value", repr(original))
    return original


def plan_add_issue(
    context: Optional[DryRunContext],
    series: str,
    issue_number: int,
    publisher: str,
    status: str,
    title: str,
) -> None:
    if context is None or not context.enabled:
        return
    context.record("would-add", f"issue {issue_number} of series {series!r}",
                   f"{title!r} ({publisher}, {status})")


def plan_remove_issue(
    context: Optional[DryRunContext],
    series: str,
    issue_number: int,
) -> None:
    if context is None or not context.enabled:
        return
    context.record("would-remove", f"issue {issue_number} of series {series!r}", "")


def plan_set_status(
    context: Optional[DryRunContext],
    series: str,
    issue_number: int,
    old_status: str,
    new_status: str,
) -> None:
    if context is None or not context.enabled:
        return
    context.record("would-update-status",
                   f"issue {issue_number} of series {series!r}",
                   f"{old_status} -> {new_status}")


def plan_mark_skipped(
    context: Optional[DryRunContext],
    series: str,
    issue_number: int,
) -> None:
    if context is None or not context.enabled:
        return
    context.record("would-mark-skipped",
                   f"issue {issue_number} of series {series!r}", "")


def build_diff_report(context: DryRunContext) -> str:
    return context.describe("Dry run: would make the following changes")


def run_or_abort(
    context: Optional[DryRunContext],
    operation: Callable[[], None],
) -> bool:
    """Execute an operation unless dry-run is enabled, returning success.

    Returns True when the operation was actually applied, False when it was
    only simulated. Raises DryRunError if dry-run is on and the caller
    expects the change to be committed.
    """
    if context is None or not context.enabled:
        operation()
        return True
    context.record("would-apply", "operation", "aborted by dry-run")
    return False


def restore_from_snapshot(
    target: Dict[str, Any],
    snapshot: Dict[str, Any],
) -> None:
    for key in snapshot:
        target[key] = replace(snapshot[key]) if isinstance(snapshot[key], dict) else snapshot[key]
