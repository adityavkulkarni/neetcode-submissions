# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        idx_map = {inorder[i]: i for i in range(len(inorder))}

        def build(l, r):
            if l > r:
                return None
            root = TreeNode(postorder.pop())
            idx = idx_map[root.val]
            root.right = build(idx+1, r)
            root.left = build(l, idx-1)
            return root
        return build(0, len(inorder)-1)


        if not inorder:
            return None
        root = TreeNode(postorder.pop())

        idx = inorder.index(root.val)
        root.right = self.buildTree(inorder[idx+1:], postorder)
        root.left = self.buildTree(inorder[:idx], postorder)
        return root