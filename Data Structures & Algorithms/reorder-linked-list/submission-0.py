# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # point towards head and implement reverse linked list
        dummy = head
        prev = None
        curr = head.next
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        return dummy
        