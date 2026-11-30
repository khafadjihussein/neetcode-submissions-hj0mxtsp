# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr = ListNode
        """Make a new linked list, 
        make it point to whatever value is smaller,
         """
        list1_arr = []
        list1_arr.append(list1)
        print(list1_arr)
        