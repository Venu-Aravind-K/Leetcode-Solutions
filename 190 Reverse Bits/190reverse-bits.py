class Solution:
    def reverseBits(self, n: int) -> int:
        s=str(bin(n))[2:]
        s="0"*(32-len(s))+s
        s=s[::-1]
        n=int(s,2)
        return n