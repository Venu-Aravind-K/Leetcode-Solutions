class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        zeroes = 0
        Max_len = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                zeroes += 1
            while zeroes > k:
                if nums[left] == 0:
                    zeroes -= 1
                left += 1

            Max_len = max(Max_len, right - left + 1)
        return Max_len