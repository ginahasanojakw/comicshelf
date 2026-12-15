# === Stage 43: Буфер журнала ===
# Project: ComicShelf
"""In-memory ring buffer for the most recent journal messages.

This module provides a fixed-capacity circular buffer that keeps only the
last N messages. It is self-contained and depends only on the standard
library, so it can be dropped into the ComicShelf codebase without touching
any other files.

Example
-------
>>> buffer = RingBuffer(max_size=3)
>>> for value in (1, 2, 3, 4):
...     buffer.push(value)
>>> print(list(buffer))
[2, 3, 4]
"""

from collections import deque


class JournalMessage:
    """A single entry stored in the ring buffer.

    Attributes
    ----------
    index: int
        The index of the message inside the buffer.
    text: str
        The message payload.
    """

    __slots__ = ("index", "text")

    def __init__(self, index, text):
        self.index = index
        self.text = text

    def __repr__(self):
        return f"JournalMessage(index={self.index!r}, text={self.text!r})"


class RingBuffer:
    """A size-limited buffer that retains only the most recent messages.

    The buffer behaves like a FIFO queue: when it is full and a new message
    is pushed, the oldest entry is discarded.

    Parameters
    ----------
    max_size: int
        The maximum number of messages the buffer can hold. Must be a
        positive integer.
    """

    def __init__(self, max_size):
        if max_size <= 0:
            raise ValueError("max_size must be a positive integer")
        self.max_size = max_size
        self._messages = deque(maxlen=max_size)

    def push(self, text):
        """Append a message to the buffer.

        The oldest message is evicted automatically when the buffer is full.

        Parameters
        ----------
        text: str
            The message to store.
        """
        self._messages.append(JournalMessage(len(self._messages), text))

    def __len__(self):
        """Return the number of messages currently held by the buffer."""
        return len(self._messages)

    def __iter__(self):
        """Iterate over the stored messages from oldest to newest."""
        return iter(self._messages)

    def __repr__(self):
        return f"RingBuffer(max_size={self.max_size}, messages={list(self._messages)!r})"
