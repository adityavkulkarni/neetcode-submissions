# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []
        Q = deque()
        res = []

        Q.append(root)

        while Q:
            res.append(Q[-1].val)
            for _ in range(len(Q)):
                cur = Q.popleft()
                if cur.left:                    
                    Q.append(cur.left)
                if cur.right:
                    Q.append(cur.right)


        return res