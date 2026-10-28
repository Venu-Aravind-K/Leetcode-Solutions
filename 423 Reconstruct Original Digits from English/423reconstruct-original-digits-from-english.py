class Solution:
    def originalDigits(self, s: str) -> str:
        counts = [0] * 10

        freq = [0] * 26
        for char in s:
            freq[ord(char) - ord('a')] += 1

        counts[0] = freq[ord('z') - ord('a')]
        counts[2] = freq[ord('w') - ord('a')]
        counts[4] = freq[ord('u') - ord('a')]
        counts[6] = freq[ord('x') - ord('a')]
        counts[8] = freq[ord('g') - ord('a')]

        counts[3] = freq[ord('h') - ord('a')] - counts[8]
        counts[5] = freq[ord('f') - ord('a')] - counts[4]
        counts[7] = freq[ord('s') - ord('a')] - counts[6]
        counts[1] = freq[ord('o') - ord('a')] - counts[0] - counts[2] - counts[4]

        counts[9] = freq[ord('i') - ord('a')] - counts[5] - counts[6] - counts[8]

        return ''.join(str(i) * counts[i] for i in range(10))