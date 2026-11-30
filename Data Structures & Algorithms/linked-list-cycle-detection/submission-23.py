# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """use fast slow pointers, 
        make them both point to the start
        advance fast by 2, slow by 1
        keep doing this whilst fast can be advanced
        this condition is when while fast.next.next
        if they point to the same ds loop detected
        else return false"""
        slow = head
        fast = head
        
        if not head.next:
            return True
        if not head.next.next:
            return True
        while fast and fast.next.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        
        return False
        
        