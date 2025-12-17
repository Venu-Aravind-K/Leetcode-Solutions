class Solution:
    def frequencySort(self, s: str) -> str:
        if s == "" or len(s) == 1:
            return s
        result = ""
        d = {}
        for i in set(s):
            d[i] = s.count(i)
        sort = dict(sorted(d.items(), key = lambda x:x[1], reverse = True))
        for i in sort:
            result = result + i*sort[i]
        return result