"""ISO 8601 ↔ BrightDate (UTC label; leap-second :60 deferred to a later release)."""

from __future__ import annotations

from datetime import datetime, timezone

from brightdate.constants import J2000_UNIX_SECONDS, SECONDS_PER_BD
from brightdate.convert import bd_from_unix_seconds


def _parse_iso_datetime(iso: str) -> datetime:
    s = iso.strip()
    if not s:
        raise TypeError(f"Invalid date string: {iso}")
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(s)
    except ValueError as err:
        raise TypeError(f"Invalid date string: {iso}") from err
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def from_iso(iso: str) -> float:
    """Parse an ISO 8601 string to a BrightDate scalar (UTC label)."""
    return bd_from_unix_seconds(_parse_iso_datetime(iso).timestamp())


def to_iso(bd: float) -> str:
    """Render a BrightDate as an ISO 8601 UTC string (millisecond precision)."""
    unix_s = bd * SECONDS_PER_BD + J2000_UNIX_SECONDS
    dt = datetime.fromtimestamp(unix_s, tz=timezone.utc)
    text = dt.isoformat(timespec="milliseconds")
    if text.endswith("+00:00"):
        return text[:-6] + "Z"
    return text
