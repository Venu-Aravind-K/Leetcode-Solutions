from collections import Counter

class Solution:
    def numSmallerByFrequency(self, queries: List[str], words: List[str]) -> List[int]:
        def frequency(word):
            smallest = min(word)
            return word.count(smallest)

        word_counts = sorted(frequency(word) for word in words)

        result = []

        for query in queries:
            count = frequency(query)
            left, right = 0, len(word_counts)

            while left < right:
                mid = (left + right) // 2

                if word_counts[mid] <= count:
                    left = mid + 1
                else:
                    right = mid

            result.append(len(word_counts) - left)

        return result