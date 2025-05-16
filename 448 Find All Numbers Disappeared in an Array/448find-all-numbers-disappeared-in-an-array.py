class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        s=set(nums)
        max = len(nums)
        new=[]
        for i in range(1,max+1):
            if i not in s:
                new.append(i)
        return new