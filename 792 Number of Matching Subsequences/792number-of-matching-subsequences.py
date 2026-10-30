from typing import List
from collections import defaultdict

class Solution:
    def numMatchingSubseq(self, s: str, words: List[str]) -> int:
        waiting = defaultdict(list)

        for word in words:
            if word:
                waiting[word[0]].append((word, 0))

        count = 0

        for char in s:
            current = waiting[char]
            waiting[char] = []

            for word, index in current:
                index += 1

                if index == len(word):
                    count += 1
                else:
                    waiting[word[index]].append((word, index))

        return count