class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        start = 1
        nums.sort()
        for i in range(len(nums)):
            if nums[i] <= 0:
                continue
            elif nums[i] == start:
                start += 1
                continue
            elif nums[i] < start:
                continue
            else:
                return start
        return start