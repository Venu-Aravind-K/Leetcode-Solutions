class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        l1=[]
        for i in (nums):
            if i!=val:
                l1.append(i)
        for i in range(len(l1)):
            nums[i]=l1[i]
        return len(l1)


            
