class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        L=[]
        split=s.split(' ')
        for i in split:
            if i!='':
                L.append(i)
        lenght=len(L[-1])
        return lenght