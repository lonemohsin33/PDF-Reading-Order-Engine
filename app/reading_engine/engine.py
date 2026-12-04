"""Rule-based PDF reading-order reconstruction. No ML models or external services.

The engine uses PDF text coordinates to group fragments into lines and blocks,
then applies geometric column ordering. It is intentionally deterministic.
"""
from __future__ import annotations

from dataclasses import dataclass
import re
from statistics import median
from typing import Iterable


@dataclass(frozen=True)
class Fragment:
    text: str
    x: float
    y: float
    width: float
    height: float


@dataclass
class TextLine:
    text: str
    x0: float
    y0: float
    x1: float
    y1: float


def _clean_fragment(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def group_lines(fragments: Iterable[Fragment], y_tolerance: float = 3.0) -> list[TextLine]:
    """Group positioned text fragments into lines using vertical proximity."""
    items = [f for f in fragments if _clean_fragment(f.text)]
    items.sort(key=lambda f: (-f.y, f.x))
    rows: list[list[Fragment]] = []
    for fragment in items:
        if not rows or abs(rows[-1][0].y - fragment.y) > max(y_tolerance, fragment.height * 0.35):
            rows.append([fragment])
        else:
            rows[-1].append(fragment)
    lines = []
    for row in rows:
        row.sort(key=lambda f: f.x)
        text = " ".join(_clean_fragment(f.text) for f in row)
        lines.append(TextLine(text, min(f.x for f in row), max(f.y for f in row),
                              max(f.x + f.width for f in row), min(f.y - f.height for f in row)))
    return lines


def detect_columns(lines: list[TextLine], page_width: float) -> list[list[TextLine]]:
    """Split lines into two columns when a stable central whitespace gutter exists."""
    if len(lines) < 6 or page_width <= 0:
        return [sorted(lines, key=lambda line: (-line.y0, line.x0))]
    # Candidate gutter: the largest gap between line starts/ends near page centre.
    center = page_width / 2
    left = [line for line in lines if line.x0 < center and line.x1 < page_width * 0.72]
    right = [line for line in lines if line.x0 >= page_width * 0.35 and line.x0 > center * 0.75]
    if len(left) < 3 or len(right) < 3:
        return [sorted(lines, key=lambda line: (-line.y0, line.x0))]
    left_edge = median(line.x1 for line in left)
    right_edge = median(line.x0 for line in right)
    if right_edge - left_edge < page_width * 0.06:
        return [sorted(lines, key=lambda line: (-line.y0, line.x0))]
    # Require the two groups to occupy distinct horizontal regions.
    return [sorted(left, key=lambda line: (-line.y0, line.x0)),
            sorted(right, key=lambda line: (-line.y0, line.x0))]


def join_lines(lines: list[TextLine]) -> str:
    """Join lines while repairing line-break hyphenation and spacing."""
    output = ""
    for line in lines:
        text = line.text.strip()
        if not text:
            continue
        if output.endswith("-") and text[:1].islower():
            output = output[:-1] + text
        elif not output:
            output = text
        elif output.endswith(("-", "—")):
            output += text
        else:
            output += " " + text
    return re.sub(r"[ \t]+", " ", output).strip()


def sentence_segments(text: str) -> list[str]:
    """Return simple deterministic sentence boundaries, retaining punctuation."""
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+(?=[\"'“‘(A-Z0-9])", text) if part.strip()]


def reconstruct_page(fragments: Iterable[Fragment], page_width: float) -> dict:
    lines = group_lines(fragments)
    columns = detect_columns(lines, page_width)
    ordered_lines = [line for column in columns for line in column]
    text = join_lines(ordered_lines)
    return {"text": text, "sentences": sentence_segments(text),
            "line_count": len(lines), "column_count": len(columns),
            "blocks": [{"text": line.text, "x0": line.x0, "y0": line.y0,
                        "x1": line.x1, "y1": line.y1} for line in ordered_lines]}
