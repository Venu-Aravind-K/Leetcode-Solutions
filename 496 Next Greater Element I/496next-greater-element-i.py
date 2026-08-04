class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        stack = []
        arr = {}

        for num in nums2:
            while stack and num > stack[-1]:
                arr[stack.pop()] = num

            stack.append(num)

        while stack:
            arr[stack.pop()] = -1

        res = [-1] * len(nums1)
        for j in range(len(nums1)):
            
            res[j] = arr[nums1[j]]
        
        return res