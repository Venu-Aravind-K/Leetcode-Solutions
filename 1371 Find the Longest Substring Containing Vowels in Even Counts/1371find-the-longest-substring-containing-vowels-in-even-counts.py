class Solution:
    def findTheLongestSubstring(self, s: str) -> int:
        mask = 0
        first_seen = {0: -1}
        answer = 0

        bits = {
            "a": 1,
            "e": 2,
            "i": 4,
            "o": 8,
            "u": 16
        }

        for i, char in enumerate(s):
            if char in bits:
                mask ^= bits[char]

            if mask in first_seen:
                answer = max(answer, i - first_seen[mask])
            else:
                first_seen[mask] = i

        return answer