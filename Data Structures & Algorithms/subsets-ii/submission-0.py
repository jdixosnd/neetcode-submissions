class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums.sort()
        def sets(i, lst):
            if i == len(nums):
                ans.append(lst[:])
                return
            
            #pick
            lst.append(nums[i])
            sets(i+1,lst)

            lst.pop()
            while i < len(nums)-1 and nums[i] == nums[i+1]:
                i+=1
            sets(i+1,lst)
        sets(0,[])
        return ans

