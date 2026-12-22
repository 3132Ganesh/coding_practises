class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        cnt=0
        h=[-1]*3
        for i,ch in enumerate(s):
            h[ord(ch)-ord('a')]=i
            if -1 not in h:
                cnt+=(1+min(h))
        return cnt           

