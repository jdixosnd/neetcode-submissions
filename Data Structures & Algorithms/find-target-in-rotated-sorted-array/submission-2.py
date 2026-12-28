class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        while l <= r:
            m = l + (r-l)//2
            if nums[m] == target:
                    return m
            if (nums[m] > nums[r] and (target > nums[m] or target <= nums[r])) or (nums[m] <= nums[r] and nums[m] < target <= nums[r]):
                l=m+1
                
            else:
                r=m-1
        return -1
            