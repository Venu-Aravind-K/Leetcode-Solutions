from typing import List

class Solution:
    def splitIntoFibonacci(self, num: str) -> List[int]:
        result = []
        n = len(num)

        def backtrack(index: int) -> bool:
            if index == n:
                return len(result) >= 3

            current = 0

            for i in range(index, n):
                if i > index and num[index] == "0":
                    break

                current = current * 10 + int(num[i])

                if current > 2**31 - 1:
                    break

                if len(result) >= 2:
                    expected = result[-1] + result[-2]

                    if current < expected:
                        continue

                    if current > expected:
                        break

                result.append(current)

                if backtrack(i + 1):
                    return True

                result.pop()

            return False

        backtrack(0)
        return result