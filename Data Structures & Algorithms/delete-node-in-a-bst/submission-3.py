# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root or root == TreeNode(key):
            return None
        dummy = root
        while root:
            if key > root.val and root.right:
                if key == root.right.val:
                    root.right = None
                else:
                    root = root.right
            elif not root.right:
                break
            elif key < root.val and root.left:
                if key == root.left.val:
                    root.left = None
                else:
                    root = root.left
            elif not root.left:
                break
        return dummy