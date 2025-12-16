class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = (right + left) // 2
            if (mid % 2 == 1 and nums[mid-1] == nums[mid]) or (mid % 2 == 0 and nums[mid+1] == nums[mid]):
                left = mid + 1
            else:
                right = mid
        return nums[left]