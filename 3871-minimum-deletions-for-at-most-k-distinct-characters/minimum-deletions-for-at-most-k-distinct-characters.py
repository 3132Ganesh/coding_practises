class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f:[str,int]={}
        for ch in s:
            f[ch]=f.get(ch,0)+1
        e=len(f)-k 
        if e<=0:
            return 0
        count=sorted(f.values())
        return sum(count[:e])
        