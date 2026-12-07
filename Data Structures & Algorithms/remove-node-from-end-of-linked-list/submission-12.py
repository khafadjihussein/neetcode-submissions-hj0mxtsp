# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        slow, fast, tail = head, head, head
        while fast.next:
            while n>1:
                fast = fast.next
                n -= 1
            slow = slow.next
            fast = fast.next
        temp = slow.next.next
        
        slow.next = temp
        return tail


        