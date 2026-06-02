"""Parse BrightDate bounds from ``btime`` stderr (``start`` / ``end`` lines)."""

from __future__ import annotations

import re

START_BD_RE = re.compile(r"^start\s+([0-9]+(?:\.[0-9]+)?)\s*$", re.MULTILINE)
END_BD_RE = re.compile(r"^end\s+([0-9]+(?:\.[0-9]+)?)\s*$", re.MULTILINE)


def parse_bd_bounds(text: str) -> tuple[float | None, float | None]:
    start_m = START_BD_RE.search(text)
    end_m = END_BD_RE.search(text)
    start = float(start_m.group(1)) if start_m else None
    end = float(end_m.group(1)) if end_m else None
    return start, end
