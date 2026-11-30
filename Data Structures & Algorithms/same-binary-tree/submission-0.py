# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def isame(node):
            if not node:
                return
            if not node.left == node.right:
                return False
            isame(node.left)
            isame(node.right)
        isame(root)
        return True
        