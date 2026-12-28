class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        ans = 0
        for item in nums:
            length = 1
            if item-1 in nums:
                continue
            else:
                temp = item
                while temp+1 in nums:
                    length+=1
                    temp += 1
            ans = max(ans,length)
        return ans