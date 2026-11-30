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
            if key > root.val:
                if root.right:
                    if root.right.val == key:
                        root.right = None
                        break
                    else:
                        root = root.right
                else:
                    break
            if key < root.val:
                if root.left:
                    if root.left.val == key:
                        root.left = None
                        break
                    else:
                        root = root.left
                else:
                    break
        return dummy
                    

        