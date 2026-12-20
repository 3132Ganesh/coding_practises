class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        
        n=len(nums)
        t=0
        for i in range(n):
            c_min=nums[i]
            c_max=nums[i]
            for j in range(i,n):
                c_min=min(c_min,nums[j])
                c_max=max(c_max,nums[j])
                t+=abs(c_min-c_max)
        return t


        