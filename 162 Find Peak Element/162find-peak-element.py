class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 0
        if len(nums) == 2:
            if nums[0] > nums[1]:
                return 0
            else:
                return 1 
        i = 0
        if nums[i] > nums[i+1]:
            return i
        i += 1
        while i + 1 < len(nums) - 1:
            if nums[i] > nums[i-1] and nums[i] > nums[i+1]:
                return i
            i += 1
        print(i)
        if nums[i+1] > nums[i]:
            return i+1
        else:
            return i