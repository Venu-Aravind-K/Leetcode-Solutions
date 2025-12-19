class Solution:
    def firstUniqChar(self, s: str) -> int:
        d = {}
        for i in s:
            d[i] = 1 + d.get(i,0)
        for i,c in enumerate(s):
            if d[c] == 1:
                return i
        return -1