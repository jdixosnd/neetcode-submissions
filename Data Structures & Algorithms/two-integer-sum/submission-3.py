class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        values = {}
        for j,item in enumerate(nums):
            if target - item in values.keys():
                return [values[target-item],j]
            values[item] = j
        return [-1,-1]