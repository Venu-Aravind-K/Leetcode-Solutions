class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        p=[]
        n=[]
        l=(len(nums))/2
        final=[]
        for i in nums:
            if i>0:
                p.append(i)
            else:
                n.append(i)
        for i in range(int(l)):
            final.append(p[i])
            final.append(n[i])
        return final

            
            

