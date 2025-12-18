class Solution:
    def smallestAbsent(self, nums: List[int]) -> int:
        avg = sum(nums) // len(nums) + 1
        while True:
            if avg <= 0:
                avg = 1
            if avg not in nums:
                return avg
            avg += 1