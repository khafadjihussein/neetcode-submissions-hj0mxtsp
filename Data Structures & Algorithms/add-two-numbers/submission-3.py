# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        arr1 = []
        arr2 = []
        while l1:
            arr1.append(l1.val)
            l1 = l1.next
        while l2:
            arr2.append(l2.val)
            l2 = l2.next
        arr1.reverse()
        arr2.reverse()
        no1= ""
        no2= ""
        for i in arr1:
            no1 += str(i)
        for i in arr2:
            no2 += str(i)
        summ = int(no1) + int(no2)
        tail = dummy = ListNode()
        for i in str(summ):
            tail.next = i
            tail = tail.next
        return dummy.next
        