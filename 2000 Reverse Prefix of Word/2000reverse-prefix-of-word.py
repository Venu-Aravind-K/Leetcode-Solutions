class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        if ch not in word:
            return word
        result = ""
        count = 0
        for i in word:
            result = result + i
            count += 1
            if i == ch:
                break
        newword = word[count:]
        result = result[::-1]
        newword = result + newword
        return newword