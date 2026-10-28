class Solution:
    def maxProduct(self, words: List[str]) -> int:
        masks = []
        lengths = []

        for word in words:
            mask = 0

            for char in word:
                mask |= 1 << (ord(char) - ord('a'))

            masks.append(mask)
            lengths.append(len(word))

        result = 0
        n = len(words)

        for i in range(n):
            for j in range(i + 1, n):
                if masks[i] & masks[j] == 0:
                    result = max(result, lengths[i] * lengths[j])

        return result