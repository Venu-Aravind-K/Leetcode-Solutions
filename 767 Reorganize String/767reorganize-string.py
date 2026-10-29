from collections import Counter
import heapq

class Solution:
    def reorganizeString(self, s: str) -> str:
        counts = Counter(s)
        n = len(s)

        if max(counts.values()) > (n + 1) // 2:
            return ""

        heap = [(-count, char) for char, count in counts.items()]
        heapq.heapify(heap)

        result = []

        while len(heap) >= 2:
            count1, char1 = heapq.heappop(heap)
            count2, char2 = heapq.heappop(heap)

            result.extend([char1, char2])

            count1 += 1
            count2 += 1

            if count1 < 0:
                heapq.heappush(heap, (count1, char1))

            if count2 < 0:
                heapq.heappush(heap, (count2, char2))

        if heap:
            count, char = heapq.heappop(heap)

            if count != -1:
                return ""

            result.append(char)

        return "".join(result)