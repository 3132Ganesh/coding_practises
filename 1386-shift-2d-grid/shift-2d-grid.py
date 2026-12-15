class Solution:
    def shiftGrid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        m=len(grid)
        n=len(grid[0])
        ans=[val for row in grid for val in row]
        k%=(m*n)
        rot=ans[-k:]+ans[:-k] if k else ans
        return [rot[i*n:(i+1)*n]for i in range(m)]
        
        