class Solution:
    def solveEquation(self, equation: str) -> str:
        left, right = equation.split("=")

        def evaluate(expr):
            x = num = 0
            i = 0
            sign = 1

            while i < len(expr):
                if expr[i] == "+":
                    sign = 1
                    i += 1
                elif expr[i] == "-":
                    sign = -1
                    i += 1

                j = i
                while j < len(expr) and expr[j].isdigit():
                    j += 1

                value = int(expr[i:j]) if j > i else 1

                if j < len(expr) and expr[j] == "x":
                    x += sign * value
                    i = j + 1
                else:
                    num += sign * value
                    i = j

            return x, num

        a, b = evaluate(left)
        c, d = evaluate(right)

        coefficient = a - c
        constant = d - b

        if coefficient == 0:
            return "Infinite solutions" if constant == 0 else "No solution"

        return f"x={constant // coefficient}"