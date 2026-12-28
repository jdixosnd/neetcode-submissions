class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        max_len = 0
        for item in nums:
            if item -1 not in nums:
                elem = item
                curr_len = 0
                while elem in nums:
                    elem+=1
                    curr_len+=1
                max_len = max(max_len,curr_len)
        return max_len
