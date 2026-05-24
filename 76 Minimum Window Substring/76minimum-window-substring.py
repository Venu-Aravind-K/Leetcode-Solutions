class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countT = Counter(t)
        need = len(countT)
        have = 0
        res = [-1, -1]
        len_res = float('inf')
        left = 0
        window = {}

        for right in range(len(s)):
            c = s[right]
            window[c] = window.get(c, 0) + 1
            
            if c in countT and window[c] == countT[c]:
                have += 1

            while have == need:
                if (right - left + 1) < len_res:
                    res = [left, right]
                    len_res = right - left + 1

                window[s[left]] -= 1

                if s[left] in t and window[s[left]] < countT[s[left]]:
                    have -= 1
                left += 1
            
        l, r = res
        return s[l:r+1] if len_res != float("inf") else ""

