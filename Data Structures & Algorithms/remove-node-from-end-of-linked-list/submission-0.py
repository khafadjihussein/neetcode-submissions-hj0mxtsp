# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        beg = head
        counter = beg
        dummy = ListNode(head.val)
        tail = dummy
        x = 0
        while x < n:
            if x < n - 1:
                        x += 1
                        counter = counter.next
                        tail.next = counter.val
            else:
                x += 1
                counter = counter.next
        counter = counter.next
        tail.next = counter
        return dummy

        # counting until we reach the nth node we then need to remove it
        