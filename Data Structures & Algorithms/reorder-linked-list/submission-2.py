# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        arr = []
        while head and head.next:
            arr.append(head.val)
            head = head.next
        l, r = 0, len(arr) - 1
        res = []
        while l<= r:
            res.append(arr[l])
            res.append(arr[r])
            l += 1
            r -= 1
        reso = ListNode(res[0])
        dummy = reso
        u = 1
        while u <= len(res) - 1:
            reso.next = res[u]
            u += 1
        return dummy
