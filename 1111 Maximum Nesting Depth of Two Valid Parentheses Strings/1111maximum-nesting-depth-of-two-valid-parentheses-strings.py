class Solution:
    def maxDepthAfterSplit(self, seq: str) -> List[int]:
        return [i % 2 if char == "(" else (i + 1) % 2
                for i, char in enumerate(seq)]