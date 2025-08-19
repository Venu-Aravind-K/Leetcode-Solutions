class Solution:
    def maxSum(self, nums: List[int], m: int, k: int) -> int:
        i = 0
        j = k
        ans = 0
        while j <= len(nums):
            if len(set(nums[i:j])) < m:
                i = i + 1
                j = j + 1
                continue
            if sum(nums[i:j]) > ans:
                ans = sum(nums[i:j])
            i = i + 1
            j = j + 1
        return ans
                