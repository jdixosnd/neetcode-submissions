import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        val  = None
        for item in nums:
            heapq.heappush(heap,-item)
        for i in range(k):
            val = -1*heapq.heappop(heap)
        return val