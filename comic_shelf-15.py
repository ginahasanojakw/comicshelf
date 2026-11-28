# === Stage 15: Статусы записей ===
# Project: ComicShelf
from enum import Enum, auto


class LifeCycleStatus(Enum):
    """Lifecycle statuses a comic issue can hold."""

    DRAFT = auto()
    RELEASED = auto()
    OUT_OF_PRINT = auto()
    ARCHIVED = auto()

    def __str__(self) -> str:
        return self.name.replace("_", " ").title()


TRANSITIONS: dict[LifeCycleStatus, set[LifeCycleStatus]] = {
    LifeCycleStatus.DRAFT: {LifeCycleStatus.RELEASED, LifeCycleStatus.ARCHIVED},
    LifeCycleStatus.RELEASED: {LifeCycleStatus.OUT_OF_PRINT, LifeCycleStatus.ARCHIVED},
    LifeCycleStatus.OUT_OF_PRINT: {LifeCycleStatus.ARCHIVED},
    LifeCycleStatus.ARCHIVED: set(),
}


def can_transition(from_status: LifeCycleStatus, to_status: LifeCycleStatus) -> bool:
    return to_status in TRANSITIONS.get(from_status, set())


def valid_transitions(status: LifeCycleStatus) -> tuple[LifeCycleStatus, ...]:
    return tuple(TRANSITIONS.get(status, set()))
