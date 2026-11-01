class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack = []
        current = []

        for char in s:
            if char == "(":
                stack.append(current)
                current = []
            elif char == ")":
                current.reverse()
                previous = stack.pop()
                previous.extend(current)
                current = previous
            else:
                current.append(char)

        return "".join(current)