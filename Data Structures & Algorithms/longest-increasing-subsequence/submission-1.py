from functools import lru_cache
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        @lru_cache(None)
        def traverse(ind,prv):
            if ind == n:
                return 0
            maxLen = 0
            if prv is None or prv < nums[ind]:
                maxLen = 1 + traverse(ind+1,nums[ind])
            maxLen = max(maxLen,traverse(ind+1,prv))
            return maxLen
        maxLen = traverse(0,None)
        return maxLen