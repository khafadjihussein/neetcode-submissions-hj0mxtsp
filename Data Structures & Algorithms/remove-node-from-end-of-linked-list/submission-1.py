# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # go to the n - 1 node, set n-1 node.next = n-1.next.next

        # if n = length of linkedlist, we return the second value, ie. head.next
        curr = head
        count = 0
        while curr.next:
            if count == n - 1:
                curr.next = curr.next.next
                return head
            curr = curr.next
            count += 1
        return head.next
        