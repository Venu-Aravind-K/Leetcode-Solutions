class Solution:
    def canMakePaliQueries(self, s: str, queries: List[List[int]]) -> List[bool]:
        prefix = [0]

        for char in s:
            prefix.append(prefix[-1] ^ (1 << (ord(char) - ord("a"))))

        result = []

        for left, right, k in queries:
            mask = prefix[right + 1] ^ prefix[left]
            odd_count = mask.bit_count()

            result.append(odd_count // 2 <= k)

        return result