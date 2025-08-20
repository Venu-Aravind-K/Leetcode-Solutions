class Solution:
    def addDigits(self, num: int) -> int:
        while num > 9:
            sum = 0
            for i in str(num):
                sum = sum + int(i)
            num = sum
        return num