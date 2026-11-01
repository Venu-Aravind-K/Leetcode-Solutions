class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        x = y = direction = 0

        for command in instructions:
            if command == "G":
                dx, dy = directions[direction]
                x += dx
                y += dy
            elif command == "L":
                direction = (direction - 1) % 4
            else:
                direction = (direction + 1) % 4

        return (x == 0 and y == 0) or direction != 0