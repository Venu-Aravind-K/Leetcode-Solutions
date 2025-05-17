class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        temp=nums
        nums=sorted(nums)
        d={}
        l=[]
        for i,val in enumerate(nums):
            if val not in d:
                d[val]=i
        for i in temp:
            l.append(d[i])
        return l
            