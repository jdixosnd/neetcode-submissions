class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        while l <= r:
            m = l + (r-l)//2
            if nums[m] == target:
                    return m
            if nums[l] <= nums[m]:              # Q1: Left is sorted
                if nums[l] <= target < nums[m]: # Q2: Is target in the left range?
                    r = m - 1
                else:
                    l = m + 1
            else:                               # Q1: Right is sorted
                if nums[m] < target <= nums[r]: # Q2: Is target in the right range?
                    l = m + 1
                else:
                    r = m - 1
        return -1
            