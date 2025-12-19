class Solution:
    def maxDepth(self, s: str) -> int:
        L = []
        count = 0
        for i in s:
            if i == "(":
                L.append(i)
                count = max(count, len(L))
            if i == ")":
                L.pop()
        return count