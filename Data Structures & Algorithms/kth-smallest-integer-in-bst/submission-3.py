# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.res = None
        self.cnt = k
        def inorder(root):
            if not root or self.cnt<=0: return
            inorder(root.left)
            # self.res.append(root.val)
            if self.res:
                return
            self.cnt -= 1
            if self.cnt == 0:
                self.res=root.val
            inorder(root.right)
        inorder(root)
        return self.res