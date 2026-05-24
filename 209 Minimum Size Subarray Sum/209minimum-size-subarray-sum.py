class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        Min = float('inf')
        Sum = 0
        left = 0
        
        for right in range(len(nums)):
            Sum = Sum + nums[right]
            while Sum >= target:
                Min = min(Min, right - left + 1)
                Sum -= nums[left]
                left += 1
        return 0 if Min == float('inf') else Min
        2,3,1,2,4