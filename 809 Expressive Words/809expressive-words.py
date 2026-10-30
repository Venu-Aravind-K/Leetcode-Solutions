from typing import List

class Solution:
    def expressiveWords(self, s: str, words: List[str]) -> int:
        def is_stretchy(word: str) -> bool:
            i = j = 0

            while i < len(s) and j < len(word):
                if s[i] != word[j]:
                    return False

                char = s[i]
                start_i = i
                start_j = j

                while i < len(s) and s[i] == char:
                    i += 1

                while j < len(word) and word[j] == char:
                    j += 1

                len_s = i - start_i
                len_word = j - start_j

                if len_s < len_word:
                    return False

                if len_s != len_word and len_s < 3:
                    return False

            return i == len(s) and j == len(word)

        return sum(is_stretchy(word) for word in words)