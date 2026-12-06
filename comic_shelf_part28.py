# === Stage 28: Ключевые метрики ===
# Project: ComicShelf
from collections import Counter


def compute_project_metrics(issues):
    if not issues:
        return {
            "total_issues": 0,
            "distinct_titles": 0,
            "distinct_publishers": 0,
            "in_progress": 0,
            "completed": 0,
            "missing": 0,
            "most_common_status": None,
        }

    total_issues = len(issues)
    distinct_titles = len({issue.title for issue in issues})
    distinct_publishers = len({issue.publisher for issue in issues})

    status_counter = Counter(issue.status for issue in issues)
    in_progress = status_counter.get("in_progress", 0)
    completed = status_counter.get("completed", 0)
    missing = status_counter.get("missing", 0)

    most_common_status = status_counter.most_common(1)[0][0]

    return {
        "total_issues": total_issues,
        "distinct_titles": distinct_titles,
        "distinct_publishers": distinct_publishers,
        "in_progress": in_progress,
        "completed": completed,
        "missing": missing,
        "most_common_status": most_common_status,
    }


def format_project_metrics(metrics):
    total_issues = metrics["total_issues"]
    distinct_titles = metrics["distinct_titles"]
    distinct_publishers = metrics["distinct_publishers"]
    in_progress = metrics["in_progress"]
    completed = metrics["completed"]
    missing = metrics["missing"]
    most_common_status = metrics["most_common_status"]

    lines = []
    lines.append("ComicShelf Project Metrics")
    lines.append("==========================")
    lines.append(f"Total issues:         {total_issues}")
    lines.append(f"Distinct titles:      {distinct_titles}")
    lines.append(f"Distinct publishers:  {distinct_publishers}")
    lines.append("-" * 30)
    lines.append(f"In progress:          {in_progress}")
    lines.append(f"Completed:            {completed}")
    lines.append(f"Missing:              {missing}")
    lines.append("-" * 30)
    lines.append(f"Most common status:   {most_common_status}")
    lines.append("-" * 30)
    return "\n".join(lines)


def print_project_metrics(metrics):
    print(format_project_metrics(metrics))
