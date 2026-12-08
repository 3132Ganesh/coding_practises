class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        t=sum(nums)
        pr=0
        ai=0
        m=float('inf')
        for i in range(n):
            pr+=nums[i]
            lf=pr//(i+1)
            suf=(t-pr)
            rs=suf//max(n-i-1,1)
            av=abs(lf-rs)
            if av<m:
                m=av
                ai=i
        return ai





        