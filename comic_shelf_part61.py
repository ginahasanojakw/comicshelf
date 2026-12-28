# === Stage 61: Проверка типов ===
# Project: ComicShelf
import functools
import inspect
from collections.abc import Sequence


class _TypeChecker:
    """Runtime type checking decorator for public functions.

    Inspects the function signature at call time and validates that every
    provided argument matches the declared parameter type. Supports the
    built-in types, the :class:`str` alias, sequence types and ``None``.
    """

    def __init__(self, expected_types):
        self.expected_types = expected_types

    def _check_value(self, name, value):
        if value is None:
            return
        if isinstance(value, self.expected_types):
            return
        raise TypeError(
            f"Argument {name!r} must be one of {self.expected_types}, "
            f"got {type(value).__name__}"
        )

    def __call__(self, func):
        signature = inspect.signature(func)
        annotations = getattr(func, "__annotations__", {})

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            bound = signature.bind(*args, **kwargs)
            bound.apply_defaults()
            for name, value in bound.arguments.items():
                expected = annotations.get(name, ...)
                if expected is not ...:
                    self._check_value(name, value)
            return func(*args, **kwargs)

        return wrapper


def typechecked(*expected_types):
    """Decorator that enforces argument types at runtime.

    Usage::

        @typechecked(str, int)
        def make_issue(title, number):
            ...
    """

    def decorator(func):
        return _TypeChecker(expected_types)(func)

    return decorator


def _is_sequence(value):
    return isinstance(value, Sequence) and not isinstance(value, (str, bytes))


@typechecked(str, int)
def create_issue(title, number):
    return {"title": title, "number": number}


@typechecked(str, int, int, int)
def add_gap(issue_title, issue_number, start, end):
    return {"issue": issue_title, "issue_number": issue_number,
            "start": start, "end": end}


@typechecked(str, Sequence)
def register_series(name, issues):
    return {"name": name, "issues": list(issues)}


@typechecked(str, int, str, int)
def mark_series_status(series_name, total, published, skipped):
    return {"series": series_name, "total": total,
            "published": published, "skipped": skipped}


if __name__ == "__main__":
    print(create_issue("Detective Comics", 27))
    print(add_gap("Detective Comics", 27, 1, 2))
    print(register_series("Detective Comics",
                          ["Detective Comics", 1, "Detective Comics", 2]))
    print(mark_series_status("Detective Comics", 731, 720, 11))
