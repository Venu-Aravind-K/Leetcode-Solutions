from typing import List
from collections import defaultdict

class Solution:
    def pyramidTransition(self, bottom: str, allowed: List[str]) -> bool:
        transitions = defaultdict(list)

        for pattern in allowed:
            transitions[pattern[:2]].append(pattern[2])

        memo = {}

        def build(row: str) -> bool:
            if len(row) == 1:
                return True

            if row in memo:
                return memo[row]

            def backtrack(index: int, next_row: str) -> bool:
                if index == len(row) - 1:
                    return build(next_row)

                pair = row[index:index + 2]

                for char in transitions[pair]:
                    if backtrack(index + 1, next_row + char):
                        return True

                return False

            memo[row] = backtrack(0, "")
            return memo[row]

        return build(bottom)