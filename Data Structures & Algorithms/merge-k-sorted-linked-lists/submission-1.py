# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        for ind, lst in enumerate(lists):
            if lst:
                heapq.heappush(heap,(lst.val,ind,lst))
            
        dummy= ListNode()
        curr = dummy

        while heap:
            val,ind,node = heapq.heappop(heap)
            curr.next = node
            curr = curr.next
            if node.next:
                heapq.heappush(heap,(node.next.val,ind,node.next))
        return dummy.next