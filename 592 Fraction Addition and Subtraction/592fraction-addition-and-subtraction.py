from fractions import Fraction

class Solution:
    def fractionAddition(self, expression: str) -> str:
        total = Fraction(0, 1)
        i = 0

        while i < len(expression):
            j = i + 1

            while j < len(expression) and expression[j] not in "+-":
                j += 1

            total += Fraction(expression[i:j])
            i = j

        return f"{total.numerator}/{total.denominator}"