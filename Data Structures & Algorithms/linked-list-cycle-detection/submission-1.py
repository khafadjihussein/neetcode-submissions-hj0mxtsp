# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        charset = set()
        while head.next:
            if head.val in charset:
                return False
            else:
                charset.add(head.next)
        return True
            

        