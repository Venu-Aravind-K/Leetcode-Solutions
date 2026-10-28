from typing import List

class Solution:
    def findMinDifference(self, timePoints: List[str]) -> int:
        minutes = []

        for time in timePoints:
            hours, mins = map(int, time.split(":"))
            minutes.append(hours * 60 + mins)

        minutes.sort()
        result = 1440

        for i in range(1, len(minutes)):
            result = min(result, minutes[i] - minutes[i - 1])

        result = min(result, minutes[0] + 1440 - minutes[-1])

        return result