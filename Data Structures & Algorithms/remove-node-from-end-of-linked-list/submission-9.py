# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy1 = dummy2 = ListNode(0, head)
        """have a pointer n nodes ahead of another
        when it reaches the end do the connection"""
        while dummy2 and n > 0:
            dummy2 = dummy2.next
        while dummy2:
            dummy2 = dummy2.next
            dummy1 = dummy1.next
        temp = dummy1.next.next
        dummy1.next = temp
        return head

        



        