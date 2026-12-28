class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []
        def sets(i, lst):
            if i == len(nums):
                ans.append(lst[:])
                return
            
            #pick
            lst.append(nums[i])
            sets(i+1,lst)

            lst.pop()
            sets(i+1,lst)
        sets(0,[])
        return ans

