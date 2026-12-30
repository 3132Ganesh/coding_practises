class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d:dict[str,int]={}
        for s in arr:
            d[s]=d.get(s,0)+1
        for s in arr:
            if d[s]==1:
                k-=1
            if k==0:
                return s
        return ""
        