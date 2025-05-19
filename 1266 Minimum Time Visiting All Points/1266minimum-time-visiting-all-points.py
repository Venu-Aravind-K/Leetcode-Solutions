class Solution:
    def minTimeToVisitAllPoints(self, points: List[List[int]]) -> int:
        x1,y1=points.pop()
        time=0
        while points:
            x2,y2=points.pop()
            time=time+max(abs(x2-x1),abs(y1-y2))
            x1,y1=x2,y2
        return time