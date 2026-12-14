# === Stage 40: Настройки из окружения ===
# Project: ComicShelf
from os import getenv, environ


PROJECT_ENV_PREFIX = "COMIC_SHELF"


def load_from_environment(mapping, prefix):
    result = {}
    for key, value in mapping.items():
        if value is None:
            continue
        env_key = prefix + "_" + key.upper()
        result[key] = getenv(env_key, value)
    return result


def load_settings_from_environment():
    return load_from_environment(
        {
            "DEFAULT_PUBLISHER": None,
            "DEFAULT_STATUS": "unreleased",
            "DEFAULT_ISSUE_NUMBER": "1",
            "DEFAULT_LANGUAGE": "en",
            "MISSING_ISSUE_LABEL": "missing",
            "MAX_ISSUES_PER_SERIES": "100",
        },
        PROJECT_ENV_PREFIX,
    )


def is_env_set(env_key):
    return getenv(env_key) is not None


def get_env_int(env_key, default=0):
    value = getenv(env_key)
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        return default


def get_env_bool(env_key, default=False):
    value = getenv(env_key)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


def get_env_float(env_key, default=0.0):
    value = getenv(env_key)
    if value is None:
        return default
    try:
        return float(value)
    except ValueError:
        return default


def get_env_list(env_key, default=None, separator=","):
    value = getenv(env_key)
    if value is None:
        return list(default) if default is not None else []
    return [item.strip() for item in value.split(separator) if item.strip()]


def with_default(env_key, default):
    value = getenv(env_key)
    return value if value is not None else default


def env_or_raise(env_key, cast=str, message=None):
    value = getenv(env_key)
    if value is None:
        raise KeyError(message or env_key)
    return cast(value)


def ensure_env_prefix(prefix):
    if not prefix:
        raise ValueError("Environment prefix must not be empty")
    return prefix
