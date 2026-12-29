class Solution:
    def climbStairs(self, n: int) -> int:
        dp = {}
        def climb(reached):
            if reached in dp:
                return dp[reached]
            if reached == n:
                return 1
            if reached > n:
                return 0
            stepCount = climb(reached+1)
            twoStepCount = climb(reached+2)
            dp[reached] = stepCount+ twoStepCount

            return dp[reached]
        return climb(0)