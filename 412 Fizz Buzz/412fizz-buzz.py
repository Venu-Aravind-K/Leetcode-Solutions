class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
        L=[]
        for i in range(n):
            if (i+1)%3==0 and (i+1)%5==0:
                L.append("FizzBuzz")
            elif (i+1)%3==0:
                L.append("Fizz")
            elif (i+1)%5==0:
                L.append("Buzz")
            else:
                L.append(str(i+1))
        return L