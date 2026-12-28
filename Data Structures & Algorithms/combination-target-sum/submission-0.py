class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        def csum(ind, curr,lst):
            if curr == target:
                ans.append(lst[:])
                return
            elif curr > target:
                return
            
            for i in range(ind,len(nums)):
                #CHOOSE
                num = nums[i]
                curr+=num
                lst.append(num)
                csum(i,curr,lst)

                #DONT CHOOSE
                lst.pop()
                curr-=num
        csum(0, 0,[])
        return ans