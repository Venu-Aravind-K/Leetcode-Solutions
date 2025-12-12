class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        d = {}
        for i in nums:
            if i not in d:
                d[i] = 1
            else:
                d[i] = d[i] + 1
        maxx = max(d.values())
        for i in d.keys():
            if d[i] == maxx:
                return i