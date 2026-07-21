class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        d = {}
        k = len(s1)

        for i in range(k):
            d[s1[i]] = d.get(s1[i], 0) + 1

        left = 0
        new_d = {}

        for right in range(len(s2)):
            new_d[s2[right]] =  new_d.get(s2[right], 0) + 1

            if right - left + 1 > k:
                new_d[s2[left]] -= 1

                if new_d[s2[left]] == 0:
                    del new_d[s2[left]]
                left += 1
                
            if right - left + 1 == k:
                if new_d == d:
                    return True
            
        return False
        