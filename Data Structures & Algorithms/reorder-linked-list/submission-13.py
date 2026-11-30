# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        array = []
        link = []
        """so we have a slow and fast pointer we want to split the list in half then re order them
        have the fast pointer reach """
        while slow:
            array.append(slow.val)
            slow = slow.next
        n = len(array)
        l, r = 0, n - 1
        while l < r:
            link.append(array[l])
            link.append(array[r])
            l += 1
            r -= 1
        res = ListNode()
        tail = res
        for i in link:
            tail.next = i
        return res.next
        
        