class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        mini = min(nums1, nums2)
        maxi = max(nums1, nums2)
        res = []
        for i in mini:
            if i in maxi:
                res.append(i)
                maxi.remove(i)
        return res