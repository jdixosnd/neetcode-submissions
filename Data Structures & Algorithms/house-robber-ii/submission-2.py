from functools import lru_cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
            
        @lru_cache(None)
        def letsRob(ind,robbed_first):
            if ind == n-1:
                if robbed_first:
                    return 0
                return nums[ind]
            if ind > n-1:
                return 0
            
            robFirst = letsRob(ind+1,robbed_first)
            robSecond = nums[ind] + letsRob(ind+2,robbed_first)
            return max(robFirst,robSecond)
            
        return max(letsRob(0, True),letsRob(1,False))