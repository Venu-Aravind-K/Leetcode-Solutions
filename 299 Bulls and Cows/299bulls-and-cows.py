from collections import Counter

class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = sum(a == b for a, b in zip(secret, guess))

        secret_counts = Counter(secret)
        guess_counts = Counter(guess)

        matches = sum(
            min(secret_counts[digit], guess_counts[digit])
            for digit in secret_counts
        )

        cows = matches - bulls

        return f"{bulls}A{cows}B"