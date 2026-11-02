from datetime import date

class Solution:
    def daysBetweenDates(self, date1: str, date2: str) -> int:
        year1, month1, day1 = map(int, date1.split("-"))
        year2, month2, day2 = map(int, date2.split("-"))

        return abs(
            (date(year1, month1, day1) - date(year2, month2, day2)).days
        )