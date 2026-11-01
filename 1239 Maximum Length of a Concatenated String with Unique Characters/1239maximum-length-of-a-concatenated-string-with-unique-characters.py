class Solution:
    def maxLength(self, arr: List[str]) -> int:
        masks = [0]
        answer = 0

        for word in arr:
            mask = 0
            valid = True

            for char in word:
                bit = 1 << (ord(char) - ord("a"))

                if mask & bit:
                    valid = False
                    break

                mask |= bit

            if not valid:
                continue

            for existing in masks:
                if existing & mask == 0:
                    new_mask = existing | mask
                    masks.append(new_mask)
                    answer = max(answer, new_mask.bit_count())

        return answer