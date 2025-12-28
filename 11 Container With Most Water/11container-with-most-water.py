class Solution:
    def maxArea(self, height: List[int]) -> int:
        Max = 0
        left = 0
        right = len(height) - 1
        cur_sum = 0

        while left < right:
            width = right - left
            cur_sum = min(height[right], height[left]) * width
            Max = max(Max, cur_sum)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return Max