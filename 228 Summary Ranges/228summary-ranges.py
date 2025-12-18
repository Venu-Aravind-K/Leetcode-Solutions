class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        if not nums:
            return []
        i = 0
        L = []
        while i < len(nums):
            start = nums[i]
            j = i
            while j + 1 < len(nums) and nums[j + 1] == nums[j]+1:
                j += 1
            if nums[j] == start:
                L.append(f"{nums[j]}")
            else:
                L.append(f"{start}->{nums[j]}")
            i = j + 1
        return L