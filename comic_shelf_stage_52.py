# === Stage 52: Постраничная навигация ===
# Project: ComicShelf
"""Page navigation helpers for ComicShelf.

Provides a terminal-independent 'next'/'previous' cursor that operates
over a flat, ordered list of items. The logic is pure and does not touch
the real terminal, so it can be reused with any rendering layer.
"""

from __future__ import annotations

from typing import List, Tuple


def clamp_index(index: int, size: int) -> int:
    """Return *index* constrained to the range [0, size - 1]."""
    if size <= 0:
        return 0
    return max(0, min(index, size - 1))


def build_page_grid(total: int, per_page: int) -> List[Tuple[int, int]]:
    """Return a list of (start, stop) slices covering every item.

    Each tuple can be handed directly to ``slice(start, stop)``.
    """
    if total <= 0 or per_page <= 0:
        return []
    grid = []
    start = 0
    while start < total:
        stop = min(start + per_page, total)
        grid.append((start, stop))
        start = stop
    return grid


class PageNavigator:
    """A stateful cursor over a list of items.

    The navigator only stores an index; it never reads or writes a
    terminal. Callers are responsible for mapping the current index to
    whatever representation they need to display.
    """

    def __init__(self, items: List) -> None:
        self.items = list(items)
        self._index = clamp_index(0, len(self.items))

    @property
    def size(self) -> int:
        return len(self.items)

    @property
    def current(self):
        return self.items[self._index] if self.items else None

    @property
    def current_index(self) -> int:
        return self._index

    def go_next(self) -> bool:
        """Move to the next item. Return False when already at the end."""
        if self._index >= self.size - 1:
            return False
        self._index += 1
        return True

    def go_previous(self) -> bool:
        """Move to the previous item. Return False when already at start."""
        if self._index <= 0:
            return False
        self._index -= 1
        return True

    def jump_to(self, index: int) -> None:
        self._index = clamp_index(int(index), self.size)

    def reset(self) -> None:
        self._index = clamp_index(0, self.size)


def describe_position(navigator: PageNavigator) -> str:
    """Human-readable description of the current location."""
    if not navigator.items:
        return "no items"
    total = navigator.size
    current = navigator.current_index + 1
    return f"{current}/{total}"
