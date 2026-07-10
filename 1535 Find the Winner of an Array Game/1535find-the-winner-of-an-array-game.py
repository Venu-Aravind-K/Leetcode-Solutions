class Solution:
    def getWinner(self, arr: List[int], k: int) -> int:
        if k >= len(arr):
            return max(arr)
        else:
            winner = arr[0]
            wins = 0
            for i in range(1, len(arr)):
                if wins == k:
                    return winner
                if winner > arr[i]:
                    wins += 1
                else:
                    winner = arr[i]
                    wins = 1
            return winner