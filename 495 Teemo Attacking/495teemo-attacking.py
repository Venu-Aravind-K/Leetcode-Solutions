class Solution:
    def findPoisonedDuration(self, timeSeries: List[int], duration: int) -> int:
        if duration <= 0:
            return 0
        res = duration
        for i in range(len(timeSeries) -1):
            if (timeSeries[i]+duration) < timeSeries[i+1]:
                res += duration
            else:
                res += timeSeries[i+1] - timeSeries[i]
        return res