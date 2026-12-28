class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        vis=[False]*n
        reach=-1
        for i in range(n):
            if lights[i]>0:
                reach=max(reach,i+lights[i])
            if i<=reach:
                vis[i]=True
        reach=n
        for i in range(n-1,-1,-1):
            if lights[i]>0:
                reach=min(reach,i-lights[i])
            if i>=reach:
                vis[i]=True
        add=0
        i=0
        while i<n:
            if vis[i]:
                i+=1
            else:
                add+=1
                i+=3
        return add
