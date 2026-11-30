# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        while list1 and list2:
            if list1.val <= list2.val: #if head of list1 leq list2, store list1.next and keep as new list1, 
                newlist1 = list1.next
                list1.next = list2
                list1 = newlist1
            else:
                newlist2 = list2.next
                list2.next = list1
                list2 = list2.next
        if list1:
            return list1
        if list2:
            return list2
            

            