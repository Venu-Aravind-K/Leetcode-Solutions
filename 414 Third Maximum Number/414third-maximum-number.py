class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        s = set(nums)
        Max1 = max(s)
        if len(s) < 3:
            return Max1
        s.remove(Max1)
        Max2 = max(s)
        s.remove(Max2)
        return max(s)