from itertools import permutations

class Solution:
    def largestTimeFromDigits(self, arr: List[int]) -> str:
        best = -1

        for p in permutations(arr):
            hours = p[0] * 10 + p[1]
            minutes = p[2] * 10 + p[3]

            if hours < 24 and minutes < 60:
                best = max(best, hours * 60 + minutes)

        if best == -1:
            return ""

        return f"{best // 60:02d}:{best % 60:02d}"