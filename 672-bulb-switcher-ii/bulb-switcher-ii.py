class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        m=min(n,3)
        seen=0
        for i in range(16):
            b1=i>>0 & 1
            b2=i>>1 & 1
            b3=i>>2 & 1
            b4=i>>3 & 1
            used=b1+b2+b3+b4
            if used<=presses and (presses-used)%2==0:
                s1,s2,s3=b1^b3^b4,b1^b2,b1^b3
                state=(s1| (s2<<1)|(s3<<2))& ((1<<m)-1)
                seen |=1<<state
        return seen.bit_count()  
        