from typing import List

class Solution:
    def ambiguousCoordinates(self, s: str) -> List[str]:
        digits = s[1:-1]

        def valid_numbers(part: str) -> List[str]:
            result = []

            if len(part) == 1 or part[0] != "0":
                result.append(part)

            for i in range(1, len(part)):
                left = part[:i]
                right = part[i:]

                if len(left) > 1 and left[0] == "0":
                    continue

                if right[-1] == "0":
                    continue

                result.append(left + "." + right)

            return result

        result = []

        for i in range(1, len(digits)):
            left_parts = valid_numbers(digits[:i])
            right_parts = valid_numbers(digits[i:])

            for left in left_parts:
                for right in right_parts:
                    result.append(f"({left}, {right})")

        return result