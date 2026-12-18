# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if not root:
            return False
        s = root.val
        if s == targetSum and (not root.left and not root.right): 
            return True
        if self.hasPathSum(root.left, targetSum-s):
            return True
        if self.hasPathSum(root.right, targetSum-s):
            return True
        return False