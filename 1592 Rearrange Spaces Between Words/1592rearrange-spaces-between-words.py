class Solution:
    def reorderSpaces(self, text: str) -> str:
        count = 0
        for i in text:
            if i == " ":
                count = count + 1
        if count == 0:
            return text
        words = text.split()
        if len(words) == 1:
            newtext = words[0] + (count * ' ')
            return newtext
        lenght = len(words)-1
        s = count // lenght
        newtext = ""
        for i in words:
            newtext = newtext + i + (s * ' ')
            count = count - s
        count += s
        newtext = list(newtext)
        newtext = "".join(newtext[ :-s])
        if count != 0:
            newtext = newtext + (" " * count)
        return newtext