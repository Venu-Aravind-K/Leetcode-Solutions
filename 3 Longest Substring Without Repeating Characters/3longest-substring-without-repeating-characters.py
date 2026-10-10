class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        Max_len = 0
        count = 0
        sub = ""
        for right in range(len(s)):
            while s[right] in sub:
                sub = sub[1:]
                count -= 1
            sub += s[right]
            count += 1
            Max_len = max(count, Max_len)
        return Max_len