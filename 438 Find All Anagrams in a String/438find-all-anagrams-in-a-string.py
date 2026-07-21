class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        d1 = {}
        for i in p:
            d1[i] = d1.get(i, 0) + 1
        
        left = 0
        k = len(p)
        d2 = {}
        res = []

        for right in range(len(s)):

            d2[s[right]] = d2.get(s[right], 0) + 1

            if right - left + 1 > k:
                d2[s[left]] -= 1

                if d2[s[left]] == 0:
                    del d2[s[left]]
                left += 1

            if right - left + 1 == k:
                if d1 == d2:
                    res.append(left)
        
        return res