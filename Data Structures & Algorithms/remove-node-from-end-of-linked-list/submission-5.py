# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """iterate through the linkedlist
        when we get to nth node, save the node afterwards
        point the current node to none
        point the prev node to the one after"""
        dummy = head
        first = head
        second = head.next
        while n > 0:
            first = first.next
            second = second.next
            n -= 1
        temp = second.next
        first.next = temp
        return dummy


        