# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head
        while curr:
            temp = curr.next # store next node
            curr.next = prev # assign our reversed head
            prev = curr # prev is now curr
            curr = temp # curr is next node
        return prev
        