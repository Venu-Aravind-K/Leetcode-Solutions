from collections import Counter

class Solution:
    def minSteps(self, s: str, t: str) -> int:
        count_s = Counter(s)
        count_t = Counter(t)

        return sum(max(0, count_s[c] - count_t[c]) for c in count_s)