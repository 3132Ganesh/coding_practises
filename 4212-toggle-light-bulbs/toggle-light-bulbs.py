class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        a=[0]*101
        for b in bulbs:
            a[b]^=1
        r=[]
        for b in range(1,101):
            if a[b]==1:
                r.append(b)
        return r

