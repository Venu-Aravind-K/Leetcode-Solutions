from typing import List
from functools import lru_cache

class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:
        @lru_cache(None)
        def compute(expr: str) -> tuple:
            results = []

            for i, char in enumerate(expr):
                if char in "+-*":
                    left = compute(expr[:i])
                    right = compute(expr[i + 1:])

                    for a in left:
                        for b in right:
                            if char == "+":
                                results.append(a + b)
                            elif char == "-":
                                results.append(a - b)
                            else:
                                results.append(a * b)

            if not results:
                return (int(expr),)

            return tuple(results)

        return list(compute(expression))