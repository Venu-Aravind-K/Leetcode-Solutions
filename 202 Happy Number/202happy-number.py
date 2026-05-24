class Solution:
    def isHappy(self, n: int) -> bool:
        res = set()
        while n != 1:
            num = list(str(n))
            temp = 0
            for i in num:
                temp += int(i) ** 2
            n = temp
            if n not in res:
                res.add(n)
            else:
                return False
        return True
