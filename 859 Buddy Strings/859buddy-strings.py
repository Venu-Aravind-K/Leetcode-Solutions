class Solution:
    def buddyStrings(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False

        if s == goal:
            return len(set(s)) < len(s)

        differences = []

        for i in range(len(s)):
            if s[i] != goal[i]:
                differences.append(i)

        return (
            len(differences) == 2
            and s[differences[0]] == goal[differences[1]]
            and s[differences[1]] == goal[differences[0]]
        )