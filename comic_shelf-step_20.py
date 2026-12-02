# === Stage 20: Месячный отчёт ===
# Project: ComicShelf
from collections import Counter
from datetime import date, timedelta


MONTHS = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]


class MonthlyReport:
    def __init__(self, releases, reference=None):
        self.releases = releases
        self.reference = reference or date.today()

    def _month_index(self, day):
        return MONTHS[day.month - 1]

    def _year(self, day):
        return day.year

    def summarize(self):
        counts = Counter(release.issue_number for release in self.releases)
        total = len(self.releases)
        most_common = counts.most_common(1)
        top_number = most_common[0][0] if most_common else None
        top_count = most_common[0][1] if most_common else 0
        unique_issues = len(counts)
        return {
            "month": self._month_index(self.reference),
            "year": self._year(self.reference),
            "total_releases": total,
            "unique_issues": unique_issues,
            "top_issue_number": top_number,
            "top_issue_count": top_count,
        }

    def previous_month(self):
        current = self.reference
        delta = timedelta(days=1)
        previous = current - delta
        while previous.month == current.month:
            previous = previous - delta
        return MonthlyReport(self.releases, previous)

    def compare(self):
        current = self.summarize()
        previous = self.previous_month().summarize()
        current_total = current["total_releases"]
        previous_total = previous["total_releases"]
        difference = current_total - previous_total
        percentage_change = (
            (difference / previous_total * 100)
            if previous_total else 0.0
        )
        return {
            "current_month": current,
            "previous_month": previous,
            "total_difference": difference,
            "percentage_change": round(percentage_change, 2),
        }


def build_monthly_report(releases, reference=None):
    return MonthlyReport(releases, reference).compare()
