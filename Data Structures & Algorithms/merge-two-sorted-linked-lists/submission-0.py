# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        prv = ListNode()
        tmp = prv
        curr1= list1
        curr2 = list2
        while curr1 and curr2:
            
            if curr1.val < curr2.val:
                prv.next = curr1
                prv = curr1
                curr1 = curr1.next
            else:
                prv.next = curr2
                prv = curr2
                curr2 = curr2.next
        while curr1:
            prv.next = curr1
            prv = curr1
            curr1 = curr1.next
        while curr2:
            prv.next = curr2
            prv = curr2
            curr2 = curr2.next
        return tmp.next