class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        right = len(people) - 1
        left = 0
        need = 0

        while left <= right:
            if people[right] + people[left] <= limit:
                left += 1
            right -= 1
            need += 1
        return need