import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        ans = []
        for end, val in enumerate(nums):
            heapq.heappush(heap,(-val,end))

            start = end - k + 1

            if start < 0:
                continue
            
            while heap[0][1] < start:
                heapq.heappop(heap)
            
            ans.append(-heap[0][0])
        return ans