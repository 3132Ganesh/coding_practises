class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        mx=0
        i=0
        n=len(nums)
        for num in range(n):
            if nums[num]==1:
                i+=1
                if mx<i:
                    mx=i
            elif nums[num]==0:
                i=0   
        return mx
