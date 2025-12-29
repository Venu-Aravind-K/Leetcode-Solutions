class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        res = []
        s = sorted(nums)
        for i in range(len(s)-1):
            if s[i] == s[i+1]:
                res.append(s[i])
                break
        for i in range(1,len(s)+1):
            if i not in s:
                res.append(i)
                break
        return res