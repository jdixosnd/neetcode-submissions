class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        missing = len(nums)  # Start with n, since indices only go up to n - 1
        for i, num in enumerate(nums):
            missing ^= i ^ num
        return missing