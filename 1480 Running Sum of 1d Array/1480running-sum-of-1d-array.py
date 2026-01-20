class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        L = [0] * len(nums)
        L[0] = nums[0]
        for i in range(1,len(nums)):
            L[i] = L[i-1] + nums[i]
        return L