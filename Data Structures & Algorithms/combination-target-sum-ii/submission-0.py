class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        candidates.sort()
        def csum(i, currSum, lst):
            if currSum == target:
                ans.append(lst[:])
                return
            elif currSum > target or i >= len(candidates):
                return
            #PICK
            lst.append(candidates[i])
            csum(i+1, currSum+candidates[i],lst)
            
            #DONT PICK
            lst.pop()

            while i+1 < len(candidates) and candidates[i] == candidates[i+1]:
                i+=1
            csum(i+1, currSum,lst)
        csum(0, 0, [])
        return ans