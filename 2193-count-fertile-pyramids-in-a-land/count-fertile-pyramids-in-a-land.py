class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_upright(mat:list[list[int]])->int:
            m,n=len(mat),len(mat[0])
            dp=[[0]*n for _ in range(m)]
            t=0
            for i in range(m-1,-1,-1):
                for j in range(n):
                    if mat[i][j]==0:
                        continue
                    if i==m-1 or j==0 or j==n-1:
                        dp[i][j]=1
                    else:
                        dp[i][j]=1+min(dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1],)
                        t+=max(0,dp[i][j]-1)
            return t
        upright=count_upright(grid)
        inverse=count_upright(grid[::-1])
        return upright+inverse            
                


        