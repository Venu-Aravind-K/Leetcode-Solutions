class Solution:
    def minimumDeleteSum(self, s1: str, s2: str) -> int:
        m, n = len(s1), len(s2)
        dp = [0] * (n + 1)

        for j in range(n - 1, -1, -1):
            dp[j] = dp[j + 1] + ord(s2[j])

        for i in range(m - 1, -1, -1):
            previous = dp[n]
            dp[n] += ord(s1[i])

            for j in range(n - 1, -1, -1):
                temp = dp[j]

                if s1[i] == s2[j]:
                    dp[j] = previous
                else:
                    dp[j] = min(
                        ord(s1[i]) + dp[j],
                        ord(s2[j]) + dp[j + 1]
                    )

                previous = temp

        return dp[0]