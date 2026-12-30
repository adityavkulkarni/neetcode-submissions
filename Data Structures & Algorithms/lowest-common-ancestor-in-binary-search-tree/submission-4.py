# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def find(self, root, node):
        if root is None: 
            return False
        if root == node:
            return True
        return self.find(root.left, node) or self.find(root.right, node)

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if p.val > q.val:
            p, q = q, p

        if p.val < root.val and q.val > root.val:
            return root
        
        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        if p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)

        cur = root

        while cur:
            if p.val < cur.val and q.val < cur.val:
                cur = cur.left
            elif p.val > cur.val and q.val > cur.val:
                cur = cur.right
            else:
                return cur
        return None

        if root is None:
            return None

        if root == p and self.find(root, q):
            return root
        if root == q and self.find(root, p):
            return root

        if root.left and root.right:
            if root.left == p and root.right == q:
                return root
            elif self.find(root.left, p) and self.find(root.right, q):
                return root
        
        lf = self.lowestCommonAncestor(root.left, p, q)
        if lf:
            return lf
        rf = self.lowestCommonAncestor(root.right, p, q)
        if rf:
            return rf
        return None
        

        