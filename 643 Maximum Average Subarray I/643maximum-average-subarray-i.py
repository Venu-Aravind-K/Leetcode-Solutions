class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        M = sum(nums[:k])
        s = M
        for i in range(k, len(nums)):
            s += nums[i]
            s -= nums[i-k]
            if s > M:
                M = s
        return M / k
