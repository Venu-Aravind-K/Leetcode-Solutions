class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        s = ""
        for i in nums:
            s += str(i)
        if '0' not in s:
            return len(s) - 1
        s = s.split('0')
        i = 0
        maxx = 0
        while i+1 < len(s):
            Sum = len(s[i]) + len(s[i+1])
            if Sum > maxx:
                maxx = Sum
            i += 1
        return maxx
        
