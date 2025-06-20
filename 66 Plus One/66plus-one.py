class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        s=""
        for i in digits:
            s=s+str(i)
        s=int(s)+1
        L=[]
        s=str(s)
        for i in s:
            L.append(int(i))
        return L