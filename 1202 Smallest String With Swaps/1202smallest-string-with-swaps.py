from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)

        for i, char in enumerate(s):
            groups[find(i)].append((char, i))

        result = list(s)

        for group in groups.values():
            chars = sorted(char for char, _ in group)
            indices = sorted(index for _, index in group)

            for index, char in zip(indices, chars):
                result[index] = char

        return "".join(result)