"""Calendar arithmetic written with loops, without the calendar module."""

MONTHS = ("January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December")
DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
LENGTHS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def days_in_month(year, month):
    if year < 1:
        raise ValueError("year must be 1 or later")
    if not 1 <= month <= 12:
        raise ValueError("month must be from 1 to 12")
    return 29 if month == 2 and is_leap(year) else LENGTHS[month - 1]


def day_number(year, month, day):
    """Days counted from 1 January of year 1, which is day 1."""
    if not 1 <= day <= days_in_month(year, month):
        raise ValueError(f"{MONTHS[month - 1]} {year} has no day {day}")
    past = year - 1
    total = past * 365 + past // 4 - past // 100 + past // 400
    for earlier in range(1, month):
        total += days_in_month(year, earlier)
    return total + day


def weekday(year, month, day):
    """0 for Monday up to 6 for Sunday. Day 1 was a Monday."""
    return (day_number(year, month, day) - 1) % 7


def weeks(year, month):
    """Rows of seven days, with 0 for the empty squares."""
    cells = [0] * weekday(year, month, 1)
    for day in range(1, days_in_month(year, month) + 1):
        cells.append(day)
    while len(cells) % 7 != 0:
        cells.append(0)
    return [cells[i:i + 7] for i in range(0, len(cells), 7)]


def render(year, month):
    lines = [f"{MONTHS[month - 1]} {year}".center(27).rstrip(),
             " ".join(name[:3] for name in DAYS)]
    for week in weeks(year, month):
        lines.append(" ".join(f"{day or '':>3}" for day in week).rstrip())
    return "\n".join(lines)


def days_between(first, second):
    """first and second are (year, month, day) tuples."""
    return abs(day_number(*first) - day_number(*second))
