class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
        count1,count2 = 0,0
        for i in nums1:
            if i in nums2:
                count1 += 1
        for i in nums2:
            if i in nums1:
                count2 += 1
        L = []
        L.append(count1)
        L.append(count2)
        return L