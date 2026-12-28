class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_ind = None
        total = 1
        ans =[]
        for ind,item in enumerate(nums):
            if item == 0 and zero_ind is None:
                zero_ind = ind
            elif item ==0 and zero_ind != None:
                return [0]*len(nums)
            else:
                total*=item
        
        if zero_ind is not None:
            ans = [0]*len(nums)
            ans[zero_ind] = total
        else:
            for item in nums:
                ans.append(total//item)
        return ans
        