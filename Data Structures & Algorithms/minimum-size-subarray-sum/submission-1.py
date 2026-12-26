class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        
        lw=float('inf')
        l=0
        r=0
        t_sum=0
        
        while r < len(nums):
            t_sum+=nums[r]
            while t_sum >= target:
                lw = min(lw, (r-l+1))
                t_sum-=nums[l]
                l+=1
            r+=1
        return 0 if lw==float('inf') else lw