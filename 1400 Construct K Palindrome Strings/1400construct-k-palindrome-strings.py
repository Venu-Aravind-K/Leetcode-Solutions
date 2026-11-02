class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        if k > len(s):
            return False

        odd_count = sum(count % 2 for count in Counter(s).values())

        return odd_count <= k