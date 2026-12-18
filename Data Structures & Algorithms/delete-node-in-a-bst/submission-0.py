# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMin(self, root):
        if root.left is None:
            return root
        return self.getMin(root.left)

    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None: return root
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else: # value equal
            if root.left is None and root.right is None:
                return None
            else:
                if root.left is None:
                    return root.right
                elif root.right is None:
                    return root.left
                else:  # 2 children
                    min_v = self.getMin(root.right).val
                    root.val = min_v
                    root.right = self.deleteNode(root.right, min_v)
        return root