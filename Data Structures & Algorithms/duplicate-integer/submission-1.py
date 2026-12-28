class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        values = set()
        for item in nums:
            if item in values:
                return True
            values.add(item)
        return False