# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        Q = []
        res = []
        if root:
            Q.append([root])
        while Q:
            cur_level = Q.pop(0)
            level_res = []
            level = []
            for node in cur_level:
                level_res.append(node.val)
                if node.left:
                    level.append(node.left)
                if node.right:
                    level.append(node.right)
            if level:
                Q.append(level)
            if level_res:
                res.append(level_res)
        return res