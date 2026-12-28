class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda k: k[0] )
        prev = intervals[0]
        ans = []
        for i in range(1, len(intervals)):
            
            if intervals[i][0]<= prev[1]:
                prev = [prev[0],max(intervals[i][1],prev[1])]
            else:
                ans.append(prev)
                prev = intervals[i]
        ans.append(prev)
        return ans