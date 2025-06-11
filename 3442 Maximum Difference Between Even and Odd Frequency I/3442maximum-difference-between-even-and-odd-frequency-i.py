class Solution:
    def maxDifference(self, s: str) -> int:
        d={}
        unique=set(s)
        for i in unique:
            count=0
            for j in s:
                if i==j:
                    count=count+1
                    d[i]=count
        even=[]
        odd=[]
        for i in d.values():
            if i%2==0:
                even.append(i)
            else:
                odd.append(i)
        evenmax=min(even)
        oddmax=max(odd)
        return oddmax-evenmax