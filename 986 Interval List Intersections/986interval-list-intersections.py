class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        res = []
        if not firstList or not secondList:
            return res
        
        first_ptr = 0
        second_ptr = 0

        while first_ptr != len(firstList) and second_ptr != len(secondList):

            start = max(firstList[first_ptr][0], secondList[second_ptr][0])
            end = min(firstList[first_ptr][1], secondList[second_ptr][1])

            if start <= end:
                res.append([start, end])
                
            if secondList[second_ptr][1] < firstList[first_ptr][1]:
                second_ptr += 1
            else:
                first_ptr += 1
        return res