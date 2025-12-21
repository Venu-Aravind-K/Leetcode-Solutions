class Solution:
    def largestPrime(self, n: int) -> int:
        is_prime = [True] * (n + 1)
        is_prime[0] = is_prime[1] = False
        p = 2
        while p*p <= n:
            if is_prime[p] == True:
                for i in range(p*p, n+1, p):
                    is_prime[i] = False
            p += 1
        prime = [num for num in range(2, n+1) if is_prime[num] == True]
        count = 0
        Max = 0
        Cur = 0
        for right in range(len(prime)):
            Cur += prime[right]
            if Cur > n:
                break
            if is_prime[Cur]:
                Max = max(Max, Cur)
        return Max
            
