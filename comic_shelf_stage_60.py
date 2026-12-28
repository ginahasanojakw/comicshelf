# === Stage 60: Обработка ошибок верхнего уровня ===
# Project: ComicShelf
"""Top-level exception handling for ComicShelf.

Defines custom exception hierarchy and provides a single entry point
that runs the program, catches errors, prints user-friendly messages,
and returns appropriate exit codes.
"""

import sys


class ComicShelfError(Exception):
    """Base exception for all ComicShelf application errors."""


class SeriesNotFoundError(ComicShelfError):
    """Raised when a requested series cannot be found."""


class IssueNotFoundError(ComicShelfError):
    """Raised when a requested issue cannot be found."""


class CollectionError(ComicShelfError):
    """Raised when the comic collection is empty or invalid."""


class StorageError(ComicShelfError):
    """Raised when data cannot be loaded or saved."""


def _describe_error(exc: ComicShelfError) -> str:
    """Return a friendly description for a caught exception."""
    messages = {
        SeriesNotFoundError: "The series you are looking for does not exist.",
        IssueNotFoundError: "The issue you are looking for does not exist.",
        CollectionError: "The comic collection is empty or invalid.",
        StorageError: "Unable to read or write the collection data.",
    }
    return messages.get(type(exc), str(exc))


def run() -> int:
    """Execute the main program logic.

    Returns:
        0 on success, 1 on a handled ComicShelfError, 2 on an unexpected
        system-level error, 3 if a specific command failed to execute.
    """
    try:
        from main import main

        return main()
    except SeriesNotFoundError as exc:
        print(f"Error: {_describe_error(exc)}")
        return 1
    except IssueNotFoundError as exc:
        print(f"Error: {_describe_error(exc)}")
        return 1
    except CollectionError as exc:
        print(f"Error: {_describe_error(exc)}")
        return 1
    except StorageError as exc:
        print(f"Error: {_describe_error(exc)}")
        return 1
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
        return 3
    except OSError as exc:
        print(f"System error: {exc}")
        return 2
    except Exception as exc:  # noqa: BLE001
        print(f"Unexpected error: {exc}")
        return 2
    return 0


def main() -> int:
    """Entry point wrapper.

    Runs the program and forwards the exit code to the process.
    """
    return run()


if __name__ == "__main__":
    sys.exit(main())
