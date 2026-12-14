class Solution:
    def findGCD(self, nums: list[int]) -> int:
        m=max(nums)
        n=min(nums)
        for i in range(min(n,m),0,-1):
            if n%i==0 and m%i==0:
                return i
        return 1



        