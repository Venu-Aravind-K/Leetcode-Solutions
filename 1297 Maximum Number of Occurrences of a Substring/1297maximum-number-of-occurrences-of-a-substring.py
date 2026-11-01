from collections import Counter

class Solution:
    def maxFreq(self, s: str, maxLetters: int, minSize: int, maxSize: int) -> int:
        count = Counter()
        letters = Counter()
        left = 0

        for right in range(len(s)):
            letters[s[right]] += 1

            if right - left + 1 > minSize:
                letters[s[left]] -= 1

                if letters[s[left]] == 0:
                    del letters[s[left]]

                left += 1

            if right - left + 1 == minSize and len(letters) <= maxLetters:
                count[s[left:right + 1]] += 1

        return max(count.values(), default=0)