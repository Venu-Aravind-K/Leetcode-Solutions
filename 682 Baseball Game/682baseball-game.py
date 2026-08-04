class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        Sum = 0

        for i in operations:
            if i == "+":
                num1, num2 = stack[-1], stack[-2]
                stack.append(num1 + num2)
                Sum += stack[-1]
            
            elif i == "C":
                Sum -= stack.pop()
                
            elif i == "D":
                top = stack[-1]
                stack.append(top * 2)
                Sum += stack[-1]

            else:
                stack.append(int(i))
                Sum += stack[-1]

        return Sum