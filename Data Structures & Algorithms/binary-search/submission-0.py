class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def recurssion(elems,ind):
            
            mid = len(elems)//2
            elem = elems[mid]
            if len(elems) == 1 and elem != target:
                return -1
            if elem == target:
                return ind+mid
            elif elem > target:
                return recurssion(elems[0:mid],ind)
            else:
                return recurssion(elems[mid:],ind+mid)
        return recurssion(nums,0)