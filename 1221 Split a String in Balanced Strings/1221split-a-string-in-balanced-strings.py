class Solution:
    def balancedStringSplit(self, s: str) -> int:
        balance = 0
        result = 0

        for char in s:
            balance += 1 if char == "R" else -1

            if balance == 0:
                result += 1

        return result