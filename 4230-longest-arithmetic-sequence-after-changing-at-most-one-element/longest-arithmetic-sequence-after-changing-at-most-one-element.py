class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        L = [1] * n
        L[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1
            else:
                L[i] = 2

        
        R = [1] * n
        R[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i]:
                R[i] = R[i + 1] + 1
            else:
                R[i] = 2

        
        left_d = [{} for _ in range(n)]
        for i in range(1, n):
            d = nums[i] - nums[i - 1]
            left_d[i][d] = left_d[i - 1].get(d, 1) + 1

        
        right_d = [{} for _ in range(n)]
        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]
            right_d[i][d] = right_d[i + 1].get(d, 1) + 1

        ans = max(L)

        
        for i in range(n):
            if i + 1 < n:
                ans = max(ans, L[i] + 1)
            if i - 1 >= 0:
                ans = max(ans, R[i] + 1)

        
        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]
            if diff % 2 == 0:
                d = diff // 2
                left_cnt = left_d[i - 1].get(d, 1)
                right_cnt = right_d[i + 1].get(d, 1)
                ans = max(ans, left_cnt + right_cnt + 1)

        return ans