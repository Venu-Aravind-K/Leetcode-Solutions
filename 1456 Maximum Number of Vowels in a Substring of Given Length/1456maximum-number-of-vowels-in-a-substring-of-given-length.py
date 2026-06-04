class Solution:
    def isVowel(self, st):
        return st in {'a', 'e', 'i', 'o', 'u'}
    def maxVowels(self, s: str, k: int) -> int:
        n = len(s)
        Max = 0
        cur = 0
        for i in range(k):
            if self.isVowel(s[i]):
                cur += 1

        Max = cur

        for i in range(k, n):
            if self.isVowel(s[i]):
                cur += 1
            if self.isVowel(s[i-k]):
                cur -= 1
            Max = max(Max, cur)
        return Max