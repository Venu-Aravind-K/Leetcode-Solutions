class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        count = 0
        L = ""
        for i in s:
            if i == ')':
                count -= 1
            if count != 0:
                L += i
            if i == '(':
                count += 1
        return L