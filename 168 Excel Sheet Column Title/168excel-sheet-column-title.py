class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        s = ""
        while columnNumber > 0:
            columnNumber -= 1
            l = columnNumber % 26
            columnNumber = columnNumber // 26
            s = s + str(chr(l+ord('A')))
        return s[::-1]