# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #recursively check root to see if it matches subroot
        def istree(node):
            if not node:
                return
            left = node.left
            right = node.right
            if node == subRoot:
                return True
            return istree(left) or istree(right)
        boolean = istree(root)
        if boolean:
            return True
        else: 
            return False
        