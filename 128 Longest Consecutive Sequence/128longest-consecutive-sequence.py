class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        nums = set(nums)

        for num in nums:
            if num - 1 not in nums:
                length = 1
                cur = num + 1

                while cur in nums:
                    cur += 1
                    length += 1

                longest = max(longest, length)

        return longest