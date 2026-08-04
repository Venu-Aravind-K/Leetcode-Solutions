class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack1 = []
        for i in s:
            if i == "#":
                if stack1 == []:
                    continue
                stack1.pop()
            else:
                stack1.append(i)
        stack2 = []
        for i in t:
            if i == "#":
                if stack2 == []:
                    continue
                stack2.pop()
            else:
                stack2.append(i)
        if stack1 == stack2:
            return True
        return False