class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        ans = []
        for ind in range(n):
            item = nums[ind]
            if item > 0:
                break
            if ind > 0 and item == nums[ind-1]:
                continue
            left = ind+1
            right = n-1
            while left < right:
                if nums[left] + nums[right] + item == 0:
                    ans.append([item,nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left < right and nums[left] == nums[left - 1]: 
                        left += 1
                    while left < right and nums[right] == nums[right + 1]: 
                        right -= 1
                elif nums[left] + nums[right] + item < 0:
                    left+=1
                else:
                    right-=1
        return ans

