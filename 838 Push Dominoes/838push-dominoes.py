class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        s = "L" + dominoes + "R"
        result = []
        previous = 0

        for i in range(1, len(s)):
            if s[i] == ".":
                continue

            middle = i - previous - 1

            if previous > 0:
                result.append(s[previous])

            if s[previous] == s[i]:
                result.append(s[i] * middle)
            elif s[previous] == "R" and s[i] == "L":
                result.append("R" * (middle // 2))
                result.append("." * (middle % 2))
                result.append("L" * (middle // 2))
            else:
                result.append("." * middle)

            previous = i

        return "".join(result)