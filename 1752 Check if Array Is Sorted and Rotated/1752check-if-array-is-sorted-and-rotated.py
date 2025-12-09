class Solution:
    def check(self, nums: List[int]) -> bool:
        if nums == sorted(nums):
            return True
        l = [1] * len(nums)
        x = 1
        while l != nums:
            for i in range(len(nums)):
                l[i] = nums[(i+x)%len(nums)]
            if l == sorted(nums):
                break
            x = x + 1
        if l == sorted(nums):
            return True
        return False

            