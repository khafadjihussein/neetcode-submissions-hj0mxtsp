# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        fast = head.next.next
        slow = head.next
        while fast and slow and head:
            if fast.val == slow.val:
                return True
            fast = head.next.next
            slow = head.next
        return False
        
        
            

        