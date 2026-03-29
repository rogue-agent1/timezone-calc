#!/usr/bin/env python3
"""Timezone calculations. Zero dependencies."""

ZONES = {
    "UTC": 0, "GMT": 0, "EST": -5, "EDT": -4, "CST": -6, "CDT": -5,
    "MST": -7, "MDT": -6, "PST": -8, "PDT": -7, "CET": 1, "CEST": 2,
    "JST": 9, "IST": 5.5, "AEST": 10, "AEDT": 11, "NZST": 12, "NZDT": 13,
    "HST": -10, "AKST": -9, "AKDT": -8, "AST": -4, "NST": -3.5,
    "CST_CN": 8, "KST": 9, "SGT": 8, "HKT": 8,
}

def convert_time(hour, minute, from_tz, to_tz):
    from_offset = ZONES.get(from_tz, 0)
    to_offset = ZONES.get(to_tz, 0)
    diff = to_offset - from_offset
    total_min = hour*60 + minute + int(diff*60)
    day_offset = 0
    while total_min < 0: total_min += 1440; day_offset -= 1
    while total_min >= 1440: total_min -= 1440; day_offset += 1
    return total_min // 60, total_min % 60, day_offset

def current_offsets():
    return dict(sorted(ZONES.items(), key=lambda x: x[1]))

def format_offset(hours):
    h = int(hours); m = int((hours - h) * 60)
    sign = "+" if hours >= 0 else "-"
    return f"UTC{sign}{abs(h):02d}:{abs(m):02d}"

def time_difference(tz1, tz2):
    return ZONES.get(tz2, 0) - ZONES.get(tz1, 0)

if __name__ == "__main__":
    h, m, d = convert_time(15, 30, "PST", "JST")
    print(f"3:30 PM PST = {h:02d}:{m:02d} JST (day {'+' if d>=0 else ''}{d})")
