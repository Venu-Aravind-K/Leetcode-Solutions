class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.strip()
        if s == '':
            return 0
        if s[0] == '+':
            s = s[1:]
            neg = False
        elif s[0] == '-':
            neg = True
            s = s[1:]
        else:
            neg = False
        i = len(s)

        nums = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
        for j in range(len(s)):
            if s[j] not in nums:
                i = j
                break
        res = s[:i]
        if res == '':
            res = 0
        else:
            res = int(res)
        if neg:
            res = -1 * res
        if res > 2147483647:
            return 2147483647
        if res < -2147483648:
            return -2147483648
        return res