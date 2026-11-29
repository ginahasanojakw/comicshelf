# === Stage 16: Смена статуса ===
# Project: ComicShelf
from enum import Enum, auto


class IssueStatus(Enum):
    """Status of a comic issue."""

    NEW = auto()
    READ = auto()
    ARCHIVED = auto()


_TRANSITIONS = {
    (IssueStatus.NEW, IssueStatus.READ): ("Started reading",),
    (IssueStatus.READ, IssueStatus.READ): ("Continued reading",),
    (IssueStatus.NEW, IssueStatus.ARCHIVED): ("Skipped without reading",),
    (IssueStatus.READ, IssueStatus.ARCHIVED): ("Finished and archived",),
}


class TransitionError(Exception):
    """Raised when an invalid status transition is requested."""


class Issue:
    def __init__(self, title, number, publisher):
        self.title = title
        self.number = number
        self.publisher = publisher
        self.status = IssueStatus.NEW

    def change_status(self, new_status, reason):
        if new_status not in IssueStatus:
            raise TransitionError(f"Unknown status: {new_status!r}")

        current = self.status
        allowed = _TRANSITIONS.get((current, new_status))
        if allowed is None:
            raise TransitionError(
                f"Cannot transition from {current.name} to {new_status.name}"
            )

        if reason not in allowed:
            raise TransitionError(
                f"Reason {reason!r} is not valid for this transition. "
                f"Allowed reasons: {', '.join(allowed)}"
            )

        self.status = new_status
        return self.status

    def __repr__(self):
        return (
            f"Issue(title={self.title!r}, number={self.number}, "
            f"publisher={self.publisher!r}, status={self.status.name})"
        )


if __name__ == "__main__":
    issue = Issue("Adventure", 1, "ACME")
    print(issue)

    issue.change_status(IssueStatus.READ, "Started reading")
    print(issue)

    issue.change_status(IssueStatus.ARCHIVED, "Finished and archived")
    print(issue)

    try:
        issue.change_status(IssueStatus.NEW, "Started reading")
    except TransitionError as exc:
        print("Rejected:", exc)

    issue2 = Issue("Quest", 3, "ACME")
    issue2.change_status(IssueStatus.SKIPPED, "Skipped without reading")
    print(issue2)
