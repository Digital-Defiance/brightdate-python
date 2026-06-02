"""Unix time ↔ BrightDate scalar conversion."""

from __future__ import annotations

import time

from brightdate.constants import J2000_UNIX_MS, J2000_UNIX_SECONDS, SECONDS_PER_BD


def bd_from_unix_seconds(unix_s: float) -> float:
    """BrightDate days since J2000.0 from Unix seconds (UTC label)."""
    return (unix_s - J2000_UNIX_SECONDS) / SECONDS_PER_BD


def bd_from_unix_ms(unix_ms: float) -> float:
    """BrightDate days since J2000.0 from Unix milliseconds (UTC label)."""
    return (unix_ms - J2000_UNIX_MS) / SECONDS_PER_BD


def bd_add_seconds(bd: float, seconds: float) -> float:
    """Add SI seconds to a BrightDate scalar (ETC: bd + Δt/86400)."""
    return bd + seconds / SECONDS_PER_BD


def now() -> float:
    """Current wall time as a BrightDate scalar (UTC label)."""
    return bd_from_unix_seconds(time.time())
