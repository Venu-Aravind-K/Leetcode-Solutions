class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        l=len(s)/2
        a=s[0:int(l)]
        b=s[int(l):]
        acount=0
        bcount=0
        vowels=['a', 'e', 'i', 'o', 'u','A', 'E', 'I', 'O', 'U']
        for i in a:
            if i in vowels:
                acount=acount+1
        for i in b:
            if i in vowels:
                bcount=bcount+1
        if acount==bcount:
            return True
        else: 
            return False
         