class Solution:
    def findAndReplacePattern(self, words: List[str], pattern: str) -> List[str]:
        def matches(word):
            forward = {}
            backward = {}

            for a, b in zip(word, pattern):
                if a in forward and forward[a] != b:
                    return False

                if b in backward and backward[b] != a:
                    return False

                forward[a] = b
                backward[b] = a

            return True

        return [word for word in words if matches(word)]