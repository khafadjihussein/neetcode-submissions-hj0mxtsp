# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head.next
        prev = None
        while curr:
            head.next = prev
            curr.next = head
            head = curr
            curr = head.next
        return head

        