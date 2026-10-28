class Solution:
    def lengthLongestPath(self, input: str) -> int:
        lengths = {0: 0}
        longest = 0

        for entry in input.split("\n"):
            depth = entry.count("\t")
            name = entry[depth:]

            if "." in name:
                longest = max(longest, lengths[depth] + len(name))
            else:
                lengths[depth + 1] = lengths[depth] + len(name) + 1

        return longest