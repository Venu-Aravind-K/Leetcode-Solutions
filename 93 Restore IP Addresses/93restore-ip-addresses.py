from typing import List

class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        result = []

        def backtrack(index: int, parts: List[str]) -> None:
            if len(parts) == 4:
                if index == len(s):
                    result.append(".".join(parts))
                return

            remaining = len(s) - index
            parts_needed = 4 - len(parts)

            if remaining < parts_needed or remaining > parts_needed * 3:
                return

            for length in range(1, 4):
                if index + length > len(s):
                    break

                part = s[index:index + length]

                if len(part) > 1 and part[0] == "0":
                    break

                if int(part) > 255:
                    break

                backtrack(index + length, parts + [part])

        backtrack(0, [])
        return result