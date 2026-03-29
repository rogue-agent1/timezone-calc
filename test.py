from timezone_calc import convert_time, format_offset, time_difference, ZONES
h, m, d = convert_time(15, 30, "PST", "EST")
assert h == 18 and m == 30 and d == 0
h2, m2, d2 = convert_time(23, 0, "EST", "JST")
assert d2 == 1  # next day
h3, m3, d3 = convert_time(2, 0, "JST", "PST")
assert d3 == -1  # previous day
assert format_offset(-8) == "UTC-08:00"
assert format_offset(5.5) == "UTC+05:30"
assert time_difference("PST", "EST") == 3
assert len(ZONES) > 20
print("timezone_calc tests passed")
