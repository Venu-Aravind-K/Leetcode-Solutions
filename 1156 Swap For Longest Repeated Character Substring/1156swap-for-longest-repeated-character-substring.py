from collections import Counter

class Solution:
    def maxRepOpt1(self, text: str) -> int:
        total = Counter(text)
        groups = []
        i = 0

        while i < len(text):
            j = i

            while j < len(text) and text[j] == text[i]:
                j += 1

            groups.append((text[i], j - i))
            i = j

        answer = 0

        for i, (char, length) in enumerate(groups):
            answer = max(answer, min(length + 1, total[char]))

            if (
                i + 2 < len(groups)
                and groups[i + 1][1] == 1
                and groups[i + 2][0] == char
            ):
                answer = max(
                    answer,
                    min(length + groups[i + 2][1] + 1, total[char])
                )

        return answer