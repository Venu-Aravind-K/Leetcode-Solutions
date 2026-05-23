class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        visited = set([beginWord])
        q = deque([(beginWord, 1)])
        wordList = set(wordList)

        while q:
            word, step = q.popleft()

            if word == endWord:
                return step
            word = list(word)

            for i in range(len(beginWord)):
                original = word[i]

                for ch in 'abcdefghijklmnopqrstuvwxyz':
                    word[i] = ch

                    if ch == original:
                        continue
                    new_word = "".join(word)

                    if new_word in wordList and new_word not in visited:
                        q.append((new_word, step + 1))
                        visited.add(new_word)
                        
                word[i] = original

        return 0