from collections import Counter

class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        available = Counter(chars)
        answer = 0

        for word in words:
            required = Counter(word)

            if all(required[c] <= available[c] for c in required):
                answer += len(word)

        return answer