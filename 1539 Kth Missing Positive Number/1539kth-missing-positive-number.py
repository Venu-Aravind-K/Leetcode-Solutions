class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        highest = arr[-1]
        missing = []
        j = 0
        for i in range(1,highest):
            if i != arr[j]:
                missing.append(i)
            else:
                j += 1
        print(missing)
        if len(missing) >= k:
            return missing[k-1]
        else:
            return highest + k - len(missing)