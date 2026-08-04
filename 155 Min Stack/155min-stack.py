class MinStack:

    def __init__(self):
        self.stack = []
        self.Min_stack = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if not self.Min_stack or value <= self.Min_stack[-1]:
            self.Min_stack.append(value)
        else:
            self.Min_stack.append(self.Min_stack[-1])

    def pop(self) -> None:
        self.stack.pop()
        self.Min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.Min_stack[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()