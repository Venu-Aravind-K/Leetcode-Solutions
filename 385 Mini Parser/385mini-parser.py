class Solution:
    def deserialize(self, s: str) -> NestedInteger:
        if s[0] != "[":
            return NestedInteger(int(s))

        stack = []
        num = ""

        for char in s:
            if char == "[":
                nested = NestedInteger()

                if stack:
                    stack[-1].add(nested)

                stack.append(nested)

            elif char == "-" or char.isdigit():
                num += char

            elif char in ",]":
                if num:
                    stack[-1].add(NestedInteger(int(num)))
                    num = ""

                if char == "]":
                    completed = stack.pop()

        return completed