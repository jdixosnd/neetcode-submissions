from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        values = defaultdict(int)
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in values.keys():
                return [values[diff], i]
            values[nums[i]] = i
        diff = target - nums[i]
        if diff in values.keys():
            return [values[diff], i]
        