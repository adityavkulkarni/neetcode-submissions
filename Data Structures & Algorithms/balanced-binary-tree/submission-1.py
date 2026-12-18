# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def get_ht(self, root):
        if root is None:
            return 0
        left = self.get_ht(root.left)
        right = self.get_ht(root.right)
        return 1 + max(left, right)


    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True
        l = self.get_ht(root.left)
        r = self.get_ht(root.right)

        if abs(l-r) <= 1:# and self.isBalanced(root.left) and self.isBalanced(root.right):
            return True
        else:
            return False