# === Stage 59: Генератор демо-данных ===
# Project: ComicShelf
import random

GENRE_POOL = (
    "Superhero", "Science Fiction", "Mystery", "Horror", "Romance",
    "Fantasy", "Comedy", "Historical", "Crime", "Adventure",
)

PUBLISHERS = (
    "Avalon Press", "Nebula Comics", "Ironclad Studios", "Mystic Ink",
    "Crimson House", "Starbound Editions", "Gothic Tales", "Silver Screen",
    "Rust & Page", "Emerald Crown",
)

TITLE_PREFIXES = (
    "The Last", "Shadow", "Eternal", "Broken", "Silent", "Forgotten",
    "Rising", "Crimson", "Lost", "Hidden", "Frozen", "Wild",
)

TITLE_KEYWORDS = (
    "Chronicles", "Legends", "Saga", "Dawn", "Empire", "Requiem",
    "Odyssey", "Legacy", "Mirage", "Vanguard", "Paradox", "Reckoning",
)

SPEAKER_NAMES = (
    "Narrator", "Captain Vega", "Old Man", "The Stranger", "Dr. Halvorsen",
    "Sister Mae", "Detective Cole", "The King", "Pixel", "Warden Grey",
)


def random_title(rng: random.Random) -> str:
    prefix = rng.choice(TITLE_PREFIXES)
    keyword = rng.choice(TITLE_KEYWORDS)
    return f"{prefix} {keyword}"


def random_publisher(rng: random.Random) -> str:
    return rng.choice(PUBLISHERS)


def random_genre(rng: random.Random) -> str:
    return rng.choice(GENRE_POOL)


def random_speaker(rng: random.Random) -> str:
    return rng.choice(SPEAKER_NAMES)


def generate_issue(rng: random.Random, series_title: str, issue_number: int) -> dict:
    return {
        "title": f"#{issue_number}",
        "series": series_title,
        "publisher": random_publisher(rng),
        "genre": random_genre(rng),
        "issue_number": issue_number,
        "page_count": rng.randint(24, 40),
        "synopsis": (
            f"In the crumbling halls of {random_title(rng)}, {random_speaker(rng)} "
            f"discovers a truth that reshapes everything. The stakes rise as "
            f"alliances fracture and old enemies return with new fury."
        ),
    }


def generate_run(rng: random.Random, series_title: str, issue_count: int) -> list:
    return [
        generate_issue(rng, series_title, i) for i in range(1, issue_count + 1)
    ]


def generate_catalog(rng: random.Random, series_count: int, issues_per_series: int) -> dict:
    catalog = {}
    for series_title in rng.sample(TITLE_PREFIXES, series_count):
        catalog[series_title] = generate_run(rng, series_title, issues_per_series)
    return catalog


def generate_gaps(rng: random.Random, issues_by_series: dict) -> list:
    gaps = []
    for series_title, issues in issues_by_series.items():
        numbers = [issue["issue_number"] for issue in issues]
        if len(numbers) >= 3:
            numbers.sort()
            for lower, upper in zip(numbers, numbers[1:]):
                if upper - lower > 1:
                    gaps.append((series_title, lower, upper))
    return gaps


def build_demo(seed: int = 1337, series_count: int = 12, issues_per_series: int = 20) -> dict:
    rng = random.Random(seed)
    return {
        "seed": seed,
        "series_count": series_count,
        "issues_per_series": issues_per_series,
        "catalog": generate_catalog(rng, series_count, issues_per_series),
        "gaps": generate_gaps(rng, {
            title: issues for title, issues in rng.sample(
                list(catalog.items()), min(series_count, series_count)
            )
        }),
    }


if __name__ == "__main__":
    demo = build_demo(seed=42, series_count=8, issues_per_series=15)
    print(f"Seed: {demo['seed']}")
    print(f"Series: {demo['series_count']}, Issues per series: {demo['issues_per_series']}")
    print(f"Issues generated: {sum(len(v) for v in demo['catalog'].values())}")
    print(f"Detected gaps: {len(demo['gaps'])}")
    for gap in demo["gaps"][:5]:
        print(f"  {gap[0]}: missing issues {gap[1]+1}..{gap[2]-1}")
    print(demo["catalog"].pop(list(demo["catalog"].keys())[0])[0])
