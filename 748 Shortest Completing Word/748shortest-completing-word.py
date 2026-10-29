from typing import List
from collections import Counter
import string

class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: List[str]) -> str:
        required = Counter(
            char.lower()
            for char in licensePlate
            if char.isalpha()
        )

        result = ""

        for word in words:
            counts = Counter(word.lower())

            if all(counts[char] >= freq for char, freq in required.items()):
                if not result or len(word) < len(result):
                    result = word

        return result