"""Parity with spec §2.2 and @brightchain/brightdate constants."""

from __future__ import annotations

import brightdate as bd


BTIME_SAMPLE = """\
real     0.000003601 days  (0.311140 s)
start    9648.252074201
end      9648.252074236
"""

J2000_ISO = "2000-01-01T11:58:55.816Z"


def test_j2000_epoch():
    assert bd.J2000_UNIX_MS == 946_727_935_816
    assert bd.J2000_UTC_UNIX_MS == bd.J2000_UNIX_MS
    assert bd.J2000_TAI_UNIX_S == 946_727_967.816
    assert abs(bd.bd_from_unix_ms(bd.J2000_UNIX_MS)) < 1e-12


def test_bd_add_one_milliday():
    base = 9648.25
    assert abs(bd.bd_add_seconds(base, 86.4) - (base + 0.001)) < 1e-9


def test_parse_btime_bounds():
    start, end = bd.parse_bd_bounds(BTIME_SAMPLE)
    assert start is not None and end is not None
    assert abs(start - 9648.252074201) < 1e-9
    assert abs(end - 9648.252074236) < 1e-9
    assert 0 < end - start < 0.001


def test_format_duration_millidays():
    assert "md" in bd.format_duration(43.2)


def test_iso_j2000_roundtrip():
    scalar = bd.from_iso(J2000_ISO)
    assert abs(scalar) < 1e-9
    assert bd.to_iso(scalar).startswith("2000-01-01T11:58:55.816")


def test_iso_invalid_raises():
    try:
        bd.from_iso("not-a-date")
    except TypeError:
        return
    raise AssertionError("expected TypeError")
