# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        while head:
            temp = head.next # store next node
            head.next = prev # assign our reversed head
            prev = head # prev is now curr
            head = temp # curr is next node
        return prev
        