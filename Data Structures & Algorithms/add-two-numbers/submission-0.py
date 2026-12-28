# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = l1
        curr2 = l2
        carry = 0
        ans = None
        head = None
        while curr1 and curr2:
            val1 = curr1.val
            val2 = curr2.val
            total = val1+val2+ carry
            carry = total // 10
            total = total % 10
            if ans:
                ans.next = ListNode(val = total)
                ans = ans.next
            else:
                ans= ListNode(val = total)
                head = ans
            curr1 = curr1.next
            curr2 = curr2.next
        while curr1:
            val1 = curr1.val
            total = val1+ carry
            carry = total // 10
            total = total % 10
            if ans:
                ans.next = ListNode(val = total)
                ans = ans.next
            else:
                ans= ListNode(val = total)
                head = ans

            curr1 = curr1.next
        while curr2:
            val2 = curr2.val
            total = val2+ carry
            carry = total // 10
            total = total % 10
            if ans:
                ans.next = ListNode(val = total)
                ans = ans.next
            else:
                ans= ListNode(val = total)
                head = ans

            curr2 = curr2.next
        if carry:
            if ans:
                ans.next = ListNode(val = carry)
                ans = ans.next
        return head

