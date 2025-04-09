class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        l=set(nums)
        l=list(l)
        if len(nums)>len(l):
            return True
        else:
            return False

        