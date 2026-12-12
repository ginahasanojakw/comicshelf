# === Stage 37: Табличный вывод ===
# Project: ComicShelf
from typing import Iterable, List, Tuple


def _truncate(value: str, width: int) -> str:
    value = "" if value is None else str(value)
    return value if len(value) <= width else value[: width - 1] + "…"


def _row_cells(row: Iterable[str], widths: List[int]) -> List[str]:
    return [
        _truncate(cell, width)
        for cell, width in zip(row, widths)
        if cell is not None
    ]


def render_table(headers: List[str], rows: List[List[str]], widths: List[int]) -> str:
    lines: List[str] = []

    lines.append("  ".join(headers).ljust("  ".join(str(w) for w in widths)))
    lines.append("  ".join("-" * w for w in widths))

    for row in rows:
        cells = _row_cells(row, widths)
        lines.append("  ".join(cells).ljust("  ".join(str(w) for w in widths)))

    return "\n".join(lines)


def format_series_table(
    series: List[Tuple[str, str, str, str]]
) -> str:
    headers = ["Title", "Issue", "Publisher", "Status"]
    widths = [16, 6, 18, 10]
    rows = [
        [
            series[i][0],
            series[i][1],
            series[i][2],
            series[i][3],
        ]
        for i in range(len(series))
    ]
    return render_table(headers, rows, widths)
