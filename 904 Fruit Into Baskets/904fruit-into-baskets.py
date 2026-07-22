class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        left = 0
        valid_fruits = {}
        Max_fruits = 0

        for right in range(len(fruits)):
            if fruits[right] in valid_fruits:
                valid_fruits[fruits[right]] += 1
            elif fruits[right] not in valid_fruits and len(valid_fruits) < 2:
                valid_fruits[fruits[right]] = 1
            else:
                while len(valid_fruits) >= 2:
                    valid_fruits[fruits[left]] -= 1
                    if valid_fruits[fruits[left]] == 0:
                        del valid_fruits[fruits[left]]
                    left += 1
                valid_fruits[fruits[right]] = 1
            Max_fruits = max(Max_fruits, right - left + 1)
        return Max_fruits