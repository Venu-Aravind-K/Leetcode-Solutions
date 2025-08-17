class Solution:
    def maximum69Number (self, num: int) -> int:
        L = []
        L.append(num)
        num = str(num)
        for i in range(len(num)-1):
            temp = num
            digit = num[i]
            if digit == "9":
                temp = num[0:i] + "6" + num[i+1:]
            else:
                temp = num[0:i] + "9" + num[i+1:]
            L.append(int(temp))
        if num[-1] == "9":
            temp = num[:-1] + "6"
        else:
            temp = num[:-1] + "9"
        L.append(int(temp))
        return max(L)