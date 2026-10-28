class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"

        negative = (numerator < 0) != (denominator < 0)
        numerator = abs(numerator)
        denominator = abs(denominator)

        integer_part = numerator // denominator
        remainder = numerator % denominator

        result = ("-" if negative else "") + str(integer_part)

        if remainder == 0:
            return result

        result += "."
        positions = {}

        while remainder != 0:
            if remainder in positions:
                index = positions[remainder]
                result = result[:index] + "(" + result[index:] + ")"
                return result

            positions[remainder] = len(result)
            remainder *= 10
            result += str(remainder // denominator)
            remainder %= denominator

        return result