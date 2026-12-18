class TreeNode:
    def __init__(self, key=0, val=0, left=None, right=None):
        self.val = val
        self.key = key
        self.left = left
        self.right = right

class BST:
    def insert(self, root: Optional[TreeNode], key: int, val) -> Optional[TreeNode]:
        if root is None:
            return TreeNode(key, val=val)
        if key < root.key:
            root.left = self.insert(root.left, key, val)
        elif key > root.key:
            root.right = self.insert(root.right, key, val)
        return root
    
    def getMin(self, root):
        if root is None: return -1
        if root.left is None:
            return root
        return self.getMin(root.left)
    
    def getMax(self, root):
        if root is None: return -1
        if root.right is None:
            return root
        return self.getMax(root.right)

    def delete(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None: return root
        if key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else: # value equal
            if root.left is None and root.right is None:
                return None
            else:
                if root.left is None:
                    return root.right
                elif root.right is None:
                    return root.left
                else:  # 2 children
                    min_v = self.getMin(root.right).key
                    root.key = min_v
                    root.right = self.delete(root.right, min_v)
        return root
    
    def inorder(self, root):
        if root is None: return []
        return(
            self.inorder(root.left) + 
            [root.key] +
            self.inorder(root.right)
        )

    def get(self, root, key):
        if root:
            if root.key == key: return root.val
            if key < root.key: return self.get(root.left, key)
            return self.get(root.right, key)
        return -1

class TreeMap:
    
    def __init__(self):
        self.root = None
        self.bst = BST()


    def insert(self, key: int, val: int) -> None:
        if self.root:
            self.root = self.bst.insert(self.root, key, val)
        else:
            self.root = TreeNode(key=key, val=val)

    def get(self, key: int) -> int:
        return self.bst.get(self.root, key)

    def getMin(self) -> int:
        if self.root is None: return -1
        return self.bst.getMin(self.root).val if self.bst.getMin(self.root) else -1

    def getMax(self) -> int:
        return self.bst.getMax(self.root).val if self.bst.getMax(self.root) else -1

    def remove(self, key: int) -> None:
        self.root = self.bst.delete(self.root, key)


    def getInorderKeys(self) -> List[int]:
        # self.bst.res = []
        return self.bst.inorder(self.root)

