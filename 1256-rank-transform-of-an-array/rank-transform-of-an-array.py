class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        a={}
        r=1
        for v in sorted(arr):
            if v not in a:
                a[v]=r
                r+=1
        return [a[v] for v in arr]
            




