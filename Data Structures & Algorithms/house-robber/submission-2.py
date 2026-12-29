class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = {}
        def traverse(i):
            if i in dp:
                return dp[i]
            if i >= len(nums):
                return 0
            
            dp[i] = max(traverse(i+1), nums[i]+traverse(i+2)) 
            return dp[i]
        return traverse(0)