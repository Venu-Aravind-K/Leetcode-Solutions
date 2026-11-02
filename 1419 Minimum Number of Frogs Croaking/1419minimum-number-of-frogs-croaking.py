class Solution:
    def minNumberOfFrogs(self, croakOfFrogs: str) -> int:
        count = [0] * 5
        active = 0
        answer = 0

        for char in croakOfFrogs:
            i = "croak".index(char)

            if i == 0:
                if active > 0 and count[4] > 0:
                    count[4] -= 1
                else:
                    active += 1
                    answer = max(answer, active)

                count[0] += 1

            else:
                if count[i - 1] == 0:
                    return -1

                count[i - 1] -= 1

                if i == 4:
                    active -= 1
                else:
                    count[i] += 1

        if active != 0 or any(count):
            return -1

        return answer