class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxx = 0
        count = 0
        for i in nums:
            if i != 0:
                count = count + 1
            else:
                if count > maxx:
                    maxx = count
                count = 0
        if count > maxx:
            maxx = count
        return maxx