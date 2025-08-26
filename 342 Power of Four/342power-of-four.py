class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n<=0:
            return False
        if (n & (n-1)) != 0: #testing if it is a power of 2, n is a power of 2 if it has only one '1' in bits and the no. before it would obv hav full '1'
            return False
        return (n & 0xAAAAAAAA) == 0