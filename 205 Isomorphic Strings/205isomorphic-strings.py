class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d1 = {}
        d2 = {}
        for i, j in zip(s, t):
            if i in d1:
                if d1[i] != j:
                    return False
            else:
                d1[i] = j
            if j in d2:
                if d2[j] != i:
                    return False
            else:
                d2[j] = i
        return True