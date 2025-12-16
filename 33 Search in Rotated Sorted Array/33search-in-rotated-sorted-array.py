class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if nums == []:
            return -1
        least = min(nums)
        index = nums.index(least)
        result = []
        for i in range(len(nums)):
            result.append(nums[(i+index)%len(nums)])
        left = 0
        right = len(nums) - 1
        print(result)
        while left <= right:
            mid = (left + right) // 2
            if target == result[mid]:
                return (mid + index) % len(result)
            elif target < result[mid]:
                right = mid - 1
            else:
                left = mid + 1
        return -1