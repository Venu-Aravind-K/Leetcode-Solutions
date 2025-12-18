class Solution:
    def minNumber(self, nums1: List[int], nums2: List[int]) -> int:
        min1 = min(nums1)
        min2 = min(nums2)
        for i in range(1,10):
            if i in nums1 and i in nums2:
                return i
        if min1 > min2:
            return min2*10 + min1
        return min1*10 + min2