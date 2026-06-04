class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        d = sum(nums)-3*(sum(set(nums)))
        return -d//2
        