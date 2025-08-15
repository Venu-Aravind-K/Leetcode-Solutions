class Solution:
    def maximumValue(self, strs: List[str]) -> int:
        L = []
        for i in strs:
            if i.isdigit():
                L.append(int(i))
            else:
                L.append(len(i))
        print(L)
        return max(L)