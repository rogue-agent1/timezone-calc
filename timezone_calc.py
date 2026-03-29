#!/usr/bin/env python3
"""timezone_calc - Timezone offset database and time conversion."""
import sys

ZONES = {
    "UTC": 0, "GMT": 0, "EST": -5, "EDT": -4, "CST": -6, "CDT": -5,
    "MST": -7, "MDT": -6, "PST": -8, "PDT": -7, "CET": 1, "CEST": 2,
    "JST": 9, "KST": 9, "IST": 5.5, "AEST": 10, "AEDT": 11,
    "NZST": 12, "NZDT": 13, "HST": -10, "AKST": -9, "AKDT": -8,
}

def convert(hour, minute, from_tz, to_tz):
    from_off = ZONES.get(from_tz.upper(), 0)
    to_off = ZONES.get(to_tz.upper(), 0)
    diff = to_off - from_off
    total_min = hour * 60 + minute + int(diff * 60)
    days = 0
    while total_min >= 1440: total_min -= 1440; days += 1
    while total_min < 0: total_min += 1440; days -= 1
    return total_min // 60, total_min % 60, days

def list_zones():
    return sorted(ZONES.items(), key=lambda x: x[1])

def offset_str(tz):
    off = ZONES.get(tz.upper(), 0)
    sign = "+" if off >= 0 else "-"
    h, m = divmod(abs(off) * 60, 60)
    return f"UTC{sign}{int(h):02d}:{int(m):02d}"

def test():
    h, m, d = convert(12, 0, "PST", "EST")
    assert h == 15 and m == 0 and d == 0
    h2, m2, d2 = convert(23, 0, "EST", "JST")
    assert h2 == 13 and d2 == 1
    h3, m3, d3 = convert(2, 0, "JST", "PST")
    assert d3 == -1
    assert offset_str("PST") == "UTC-08:00"
    assert offset_str("IST") == "UTC+05:30"
    assert offset_str("UTC") == "UTC+00:00"
    print("timezone_calc: all tests passed")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("Usage: timezone_calc.py --test")
