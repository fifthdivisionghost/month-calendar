import calendar
import datetime
import unittest

import month


class MonthTests(unittest.TestCase):
    def test_matches_the_standard_library(self):
        checker = calendar.Calendar()
        for year in list(range(1895, 2106)) + [1, 4, 100, 400, 9999]:
            self.assertEqual(month.is_leap(year), calendar.isleap(year))
            for number in range(1, 13):
                first, length = calendar.monthrange(year, number)
                self.assertEqual(month.weekday(year, number, 1), first)
                self.assertEqual(month.days_in_month(year, number), length)
        for number in range(1, 13):
            self.assertEqual(month.weeks(2026, number), checker.monthdayscalendar(2026, number))

    def test_day_number(self):
        for date in ((1, 1, 1), (2000, 2, 29), (2026, 12, 25)):
            self.assertEqual(month.day_number(*date), datetime.date(*date).toordinal())

    def test_days_between(self):
        self.assertEqual(month.days_between((2024, 2, 28), (2024, 3, 1)), 2)
        self.assertEqual(month.days_between((2024, 3, 1), (2024, 2, 28)), 2)

    def test_render(self):
        lines = month.render(2027, 2).split("\n")
        self.assertEqual(lines[1], "Mon Tue Wed Thu Fri Sat Sun")
        self.assertEqual(lines[2], "  1   2   3   4   5   6   7")
        self.assertEqual(len(lines), 6)

    def test_rejects_bad_dates(self):
        for date in ((2023, 2, 29), (2024, 13, 1), (2024, 0, 1), (0, 1, 1), (2024, 4, 31)):
            with self.subTest(date=date), self.assertRaises(ValueError):
                month.day_number(*date)


if __name__ == "__main__":
    unittest.main()
