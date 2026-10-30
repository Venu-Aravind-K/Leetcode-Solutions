from typing import List
from collections import Counter

class Solution:
    def wordSubsets(self, words1: List[str], words2: List[str]) -> List[str]:
        required = Counter()

        for word in words2:
            counts = Counter(word)

            for char, count in counts.items():
                required[char] = max(required[char], count)

        result = []

        for word in words1:
            counts = Counter(word)

            if all(counts[char] >= count for char, count in required.items()):
                result.append(word)

        return result