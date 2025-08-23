class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        Even = []
        Odd = []
        for i in nums:
            if i%2 == 0:
                Even.append(i)
            else:
                Odd.append(i)
        return Even + Odd