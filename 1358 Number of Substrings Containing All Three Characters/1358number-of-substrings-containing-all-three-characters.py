class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        count = {"a": 0, "b": 0, "c": 0}
        left = 0
        result = 0

        for right, char in enumerate(s):
            count[char] += 1

            while all(count[c] > 0 for c in "abc"):
                result += len(s) - right
                count[s[left]] -= 1
                left += 1

        return result