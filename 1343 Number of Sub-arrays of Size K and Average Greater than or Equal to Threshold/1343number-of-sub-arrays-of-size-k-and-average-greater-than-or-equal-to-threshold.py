class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        left = 0
        Sum = 0
        Count = 0
        for right in range(len(arr)):
            Sum += arr[right]
            if right - left + 1 > k:
                Sum -= arr[left]
                left += 1
            if right - left + 1 == k:
                avg = Sum / k
                if avg >= threshold:
                    Count += 1
        return Count