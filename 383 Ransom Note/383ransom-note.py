class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        L = list(ransomNote)
        for i in magazine:
            if i in L:
                L.remove(i)
        return L == []