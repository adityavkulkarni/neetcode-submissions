# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx_map = {inorder[i]: i for i in range(len(inorder))}
        self.pre = 0
        def build(l, r):
            if l > r: return None
            root = TreeNode(preorder[self.pre])
            self.pre+=1
            idx = idx_map[root.val]
            root.left = build(l, idx-1)
            root.right = build(idx+1, r)
            return root
        return build(0, len(inorder)-1)
        '''
        if not preorder or not inorder:
            return None
        root = TreeNode(preorder[0])

        idx = inorder.index(preorder[0])

        root.left = self.buildTree(preorder[1:idx+1], inorder[:idx])
        root.right = self.buildTree(preorder[idx+1: ], inorder[idx+1:])
        return root'''