# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.stack = []
        self.cur = root
        self.root = root
        
    def next(self) -> int:
        if self.cur:
            self.stack.append(self.cur)
            self.cur = self.cur.left
            return self.next()
        else:
            self.cur = self.stack.pop()
            ret_val = self.cur.val
            self.cur = self.cur.right
            return ret_val
        

    def hasNext(self) -> bool:
        # print(f"cur: {self.cur is not None} stack: {[c.val for c in self.stack]}")
        return bool(self.cur or len(self.stack))
        


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()