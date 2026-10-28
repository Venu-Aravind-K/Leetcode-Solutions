class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"

        num &= 0xFFFFFFFF
        digits = "0123456789abcdef"
        result = []

        while num:
            result.append(digits[num & 15])
            num >>= 4

        return "".join(reversed(result))