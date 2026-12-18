# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        stack = []
        cur = root
        res = []

        while cur or stack:
            if cur:
                res.append(cur.val)
                stack.append(cur)
                cur = cur.right
            else:
                cur = stack.pop()
                cur = cur.left

        res.reverse()
        return res
        
        stack = [root]
        visited = [False]
        res = []
        while stack:
            cur = stack.pop()
            v = visited.pop()
            if cur:
                if v:
                    res.append(cur.val)
                else:
                    stack.append(cur) # root
                    visited.append(True)
                    stack.append(cur.right) # left first then right; so stack reverese order
                    visited.append(False)
                    stack.append(cur.left)
                    visited.append(False)
        return res
        