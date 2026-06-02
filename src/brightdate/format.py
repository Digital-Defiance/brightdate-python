"""Human-readable BrightDate and duration strings."""

from __future__ import annotations

import time

from brightdate.convert import bd_add_seconds, bd_from_unix_seconds
from brightdate.constants import SECONDS_PER_BD, SECONDS_PER_MD


def format_bd_scalar(bd: float, *, precision: int = 5) -> str:
    """Format a scalar as ``BD …`` or ``PBD …`` (pre-epoch uses positive prefix)."""
    if bd >= 0:
        return f"BD {bd:.{precision}f}".rstrip("0").rstrip(".")
    return f"PBD {abs(bd):.{precision}f}".rstrip("0").rstrip(".")


def format_duration(seconds: float) -> str:
    """Elapsed time: millidays below one md, else days + millidays."""
    if seconds < 0:
        seconds = 0.0
    md = seconds / SECONDS_PER_MD
    if seconds < SECONDS_PER_MD:
        return f"{md:.2f} md"
    days = seconds / SECONDS_PER_BD
    return f"{days:.5f} d ({md:.1f} md)"


def format_etc(seconds_from_now: float, *, now_bd: float | None = None) -> str:
    """Estimated completion time as a BrightDate label."""
    base = now_bd if now_bd is not None else bd_from_unix_seconds(time.time())
    return format_bd_scalar(bd_add_seconds(base, seconds_from_now))


def format_bd_bounds(
    start_bd: float | None,
    end_bd: float | None,
    *,
    precision: int = 6,
) -> str | None:
    if start_bd is None or end_bd is None:
        return None
    return f"BD {start_bd:.{precision}f} → {end_bd:.{precision}f}"
