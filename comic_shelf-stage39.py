# === Stage 39: Настройки приложения ===
# Project: ComicShelf
from copy import deepcopy


DEFAULT_APPLICATION_SETTINGS = {
    "title": "ComicShelf",
    "language": "en",
    "date_format": "%Y-%m-%d",
    "number_format": "%03d",
    "issue_sort_order": "by_number",
    "status_filter": "all",
    "grid_columns": 5,
    "grid_rows": 8,
    "theme": "light",
    "grid_rows": 8,
    "theme": "light",
}

ALLOWED_DATE_FORMATS = ("%Y-%m-%d", "%m/%d/%Y", "%d-%m-%Y")
ALLOWED_LANGUAGE_CODES = ("en", "ru", "de", "fr")
ALLOWED_SORT_ORDERS = ("by_number", "by_title", "by_publish_date")
ALLOWED_STATUS_FILTERS = ("all", "published", "unpublished", "discontinued")
ALLOWED_THEMES = ("light", "dark", "system")


def normalize_date_format(value):
    if value not in ALLOWED_DATE_FORMATS:
        raise ValueError(
            f"Invalid date_format: {value!r}. "
            f"Expected one of {ALLOWED_DATE_FORMATS}."
        )
    return value


def normalize_language(value):
    if value not in ALLOWED_LANGUAGE_CODES:
        raise ValueError(
            f"Invalid language: {value!r}. "
            f"Expected one of {ALLOWED_LANGUAGE_CODES}."
        )
    return value


def normalize_sort_order(value):
    if value not in ALLOWED_SORT_ORDERS:
        raise ValueError(
            f"Invalid issue_sort_order: {value!r}. "
            f"Expected one of {ALLOWED_SORT_ORDERS}."
        )
    return value


def normalize_status_filter(value):
    if value not in ALLOWED_STATUS_FILTERS:
        raise ValueError(
            f"Invalid status_filter: {value!r}. "
            f"Expected one of {ALLOWED_STATUS_FILTERS}."
        )
    return value


def normalize_theme(value):
    if value not in ALLOWED_THEMES:
        raise ValueError(
            f"Invalid theme: {value!r}. "
            f"Expected one of {ALLOWED_THEMES}."
        )
    return value


def validate_settings(settings):
    if not isinstance(settings, dict):
        raise TypeError(
            f"settings must be a dict, got {type(settings).__name__}."
        )

    if "title" in settings:
        settings["title"] = str(settings["title"])

    if "language" in settings:
        settings["language"] = normalize_language(settings["language"])

    if "date_format" in settings:
        settings["date_format"] = normalize_date_format(settings["date_format"])

    if "number_format" in settings:
        settings["number_format"] = str(settings["number_format"])

    if "issue_sort_order" in settings:
        settings["issue_sort_order"] = normalize_sort_order(
            settings["issue_sort_order"]
        )

    if "status_filter" in settings:
        settings["status_filter"] = normalize_status_filter(
            settings["status_filter"]
        )

    if "grid_columns" in settings:
        columns = settings["grid_columns"]
        if not isinstance(columns, int) or columns < 1:
            raise ValueError("grid_columns must be a positive integer.")
        settings["grid_columns"] = columns

    if "grid_rows" in settings:
        rows = settings["grid_rows"]
        if not isinstance(rows, int) or rows < 1:
            raise ValueError("grid_rows must be a positive integer.")
        settings["grid_rows"] = rows

    if "theme" in settings:
        settings["theme"] = normalize_theme(settings["theme"])

    return settings


def get_application_settings(partial=None):
    merged = deepcopy(DEFAULT_APPLICATION_SETTINGS)
    if partial is not None:
        merged = validate_settings(deepcopy(partial))
        merged.update(partial)
        merged = validate_settings(merged)
    return merged


def get_settings_value(name, default=None):
    if name not in DEFAULT_APPLICATION_SETTINGS:
        raise KeyError(f"Unknown settings key: {name!r}.")
    return DEFAULT_APPLICATION_SETTINGS[name]
