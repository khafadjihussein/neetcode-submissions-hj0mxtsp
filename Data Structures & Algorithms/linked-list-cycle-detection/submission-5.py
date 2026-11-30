# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head.next.next:
            fast = head.next.next
        else:
            return False
        if head.next:
            slow = head.next
        else:
            return False
        while fast and slow and head:
            if fast is slow:
                return True
            fast = fast.next.next
            slow = slow.next
        return False
        
        
            

        