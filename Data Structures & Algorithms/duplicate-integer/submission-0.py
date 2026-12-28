from collections import defaultdict
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        elements = defaultdict(int)
        for elem in nums:
            if elements[elem] >=1:
                return True
            elements[elem]+=1
        return False
            