class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        d = {}
        s = s.split()
        if len(pattern) != len(s):
            return False
        for i in range(len(pattern)):
            if pattern[i] not in d:
                d[pattern[i]] = s[i]
            if pattern[i] in d:
                if d[pattern[i]] != s[i]:
                    return False
        values = list(d.values())
        if len(values) != len(set(values)):
            return False
        return True