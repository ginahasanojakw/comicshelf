# === Stage 57: Проверки на случайных данных ===
# Project: ComicShelf
import random


def generate_random_issue(seed: int = 42) -> dict:
    """Generate a random comic issue with a fixed seed for property testing."""
    rng = random.Random(seed)
    titles = [
        "The Last Voyage",
        "Echoes of Tomorrow",
        "City of Ashes",
        "Whispers in the Dark",
        "The Silent Frontier",
        "Neon Nights",
        "Crimson Horizon",
        "The Forgotten Path",
    ]
    publishers = ["Apex Comics", "Nova Press", "Titan Books", "Quantum Ink"]
    issue_number = rng.randint(1, 200)
    return {
        "title": rng.choice(titles),
        "number": issue_number,
        "publisher": rng.choice(publishers),
        "status": rng.choice(["released", "in_progress", "on_hold", "cancelled"]),
    }


def generate_random_series(seed: int = 42) -> dict:
    """Generate a random comic series with a fixed seed for property testing."""
    rng = random.Random(seed + 1)
    titles = [
        "Starfall Chronicles",
        "The Iron Legion",
        "Shadow Realm",
        "Digital Uprising",
        "Ocean's Fury",
        "Crown of Thorns",
        "Void Walker",
        "Eternal Winter",
    ]
    publisher = rng.choice(["Apex Comics", "Nova Press", "Titan Books", "Quantum Ink"])
    issue_count = rng.randint(1, 50)
    return {
        "title": rng.choice(titles),
        "publisher": publisher,
        "issue_count": issue_count,
    }


def build_random_dataset(seed: int = 42) -> tuple:
    """Build a dataset of series and issues for property testing with a fixed seed."""
    rng = random.Random(seed)
    series = []
    issues = []
    series_count = rng.randint(1, 10)
    for i in range(series_count):
        series.append(generate_random_series(seed + i))
        issue_count = series[i]["issue_count"]
        for j in range(issue_count):
            issues.append(generate_random_issue(seed + i * 100 + j))
    return series, issues
