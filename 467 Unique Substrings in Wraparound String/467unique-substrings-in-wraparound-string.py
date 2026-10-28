class Solution:
    def findSubstringInWraproundString(self, s: str) -> int:
        longest = [0] * 26
        current = 0

        for i, char in enumerate(s):
            if i > 0 and (ord(char) - ord(s[i - 1])) % 26 == 1:
                current += 1
            else:
                current = 1

            index = ord(char) - ord('a')
            longest[index] = max(longest[index], current)

        return sum(longest)