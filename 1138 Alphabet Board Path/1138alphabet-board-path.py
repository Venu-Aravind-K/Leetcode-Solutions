class Solution:
    def alphabetBoardPath(self, target: str) -> str:
        result = []
        x = y = 0

        for char in target:
            nx, ny = divmod(ord(char) - ord("a"), 5)

            if y > ny:
                result.append("L" * (y - ny))
            if x > nx:
                result.append("U" * (x - nx))
            if x < nx:
                result.append("D" * (nx - x))
            if y < ny:
                result.append("R" * (ny - y))

            result.append("!")
            x, y = nx, ny

        return "".join(result)