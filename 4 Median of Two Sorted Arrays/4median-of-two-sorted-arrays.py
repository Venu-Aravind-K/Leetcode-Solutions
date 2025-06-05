class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums=[]
        nums.extend(nums1)
        nums.extend(nums2)
        nums.sort()
        if len(nums)%2==0:
            m=int(len(nums)/2)
            median=(nums[m]+nums[m-1])/2
        else:
            x=int(len(nums)/2)
            median=nums[x]
            median=float(median)
        return median