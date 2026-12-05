# === Stage 27: Календарная сетка ===
# Project: ComicShelf
from calendar import monthrange


class CalendarView:
    def __init__(self, series_name, issues):
        self.series_name = series_name
        self.issues = sorted(issues, key=lambda i: i.number)

    def _day_of_week(self, year, month, day):
        return (monthrange(year, month)[0] + day - 1) % 7

    def render(self):
        lines = []
        lines.append(self.series_name)
        for year, month in self.issues:
            total_days = monthrange(year, month)[1]
            header = f"{month:02d}/{year}"
            lines.append(header)
            first = self._day_of_week(year, month, 1)
            lines.append(" ".join([""] * first))
            for day in range(1, total_days + 1):
                issue = next(
                    (i for i in self.issues if i.year == year and i.month == month and i.day == day), None
                )
                if issue:
                    lines.append(issue.title.ljust(20) + f"#{issue.number}")
                else:
                    lines.append("".ljust(20))
            lines.append("")
        return "\n".join(lines)


class Issue:
    def __init__(self, year, month, day, title, number):
        self.year = year
        self.month = month
        self.day = day
        self.title = title
        self.number = number


if __name__ == "__main__":
    sample = CalendarView(
        "Doom Patrol",
        [
            Issue(2023, 1, 5, "The New Normal", 12),
            Issue(2023, 1, 19, "Cold Snap", 13),
            Issue(2023, 2, 3, "The Big Bang", 14),
            Issue(2023, 2, 17, "A New Beginning", 15),
        ],
    )
    print(sample.render())
