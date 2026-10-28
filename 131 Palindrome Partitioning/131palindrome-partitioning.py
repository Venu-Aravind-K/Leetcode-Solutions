from typing import List

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []
        path = []
        n = len(s)

        def backtrack(start: int) -> None:
            if start == n:
                result.append(path[:])
                return

            for end in range(start, n):
                part = s[start:end + 1]

                if part == part[::-1]:
                    path.append(part)
                    backtrack(end + 1)
                    path.pop()

        backtrack(0)
        return result