class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        suffix = []
        val = 1
        ans = []
        n=len(nums)
        suffix = [1]*(n+1)
        for num in nums:
            val*=num
            prefix.append(val)
        val =1
        for ind in range(n - 1, -1, -1):
            val*=nums[ind]
            suffix[ind] = val
        suffix.append(1)
        for ind in range(n):
            ans.append(prefix[ind]*suffix[ind+1])

        return ans