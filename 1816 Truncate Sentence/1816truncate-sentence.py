class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        L = ""
        l = s.split()
        for i in range(k):
            if i == k-1:
                L = L + l[i]
            else:
                L = L + l[i] + " "
        return L