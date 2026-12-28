class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        elems = None
        def get_list(start,end):
            if start > end:
                return None
            middle = start + (end -start) // 2
            if matrix[middle][0] <= target and matrix[middle][-1] >= target:
                return matrix[middle]
            elif matrix[middle][-1] < target:
                return get_list(middle+1,end)
            else:
                return get_list(start,middle-1)
        
        def find_elem(start,end):
            if start > end:
                return False
            middle = start + (end-start)//2
            if elems[middle] == target:
                return True
            elif elems[middle] > target:
                return find_elem(start,middle-1)
            else:
                return find_elem(middle+1,end)
        
        elems = get_list(0,len(matrix)-1)
        if not elems:
            return False
        is_exist = find_elem(0,len(elems)-1)
        return is_exist if is_exist else False
        

                