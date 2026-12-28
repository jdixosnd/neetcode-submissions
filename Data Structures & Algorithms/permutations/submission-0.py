class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        def traverse(curr):
            if len(curr) == len(nums):
                ans.append(curr[:])
            for i in nums:
                if i not in curr:
                    curr.append(i)
                    traverse(curr)
                    curr.pop()
        traverse([])
        return ans