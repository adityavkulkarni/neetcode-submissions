class Solution:
    def buildTree(self, preorder, inorder):
        if not preorder: return None
        if len(preorder) == 1:
            return TreeNode(preorder[0])
        root = preorder[0]
        root_inorder = inorder.index(root)
        L_inorder = inorder[:root_inorder]
        R_inorder = inorder[root_inorder + 1:]
        L_preoder = preorder[1:1+len(L_inorder)]
        R_preoder = preorder[1+len(L_inorder):]

        tree_root = TreeNode(root)
        tree_root.left = self.buildTree(L_preoder, L_inorder)
        tree_root.right = self.buildTree(R_preoder, R_inorder)
        return tree_root