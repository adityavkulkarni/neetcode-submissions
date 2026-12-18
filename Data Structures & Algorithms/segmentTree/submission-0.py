class Node:
    def __init__(self, L_index, R_index, total=0):
        self.L = L_index
        self.R = R_index
        self.total = total
        self.left = None
        self.right = None


class SegmentTree:
    def __init__(self, nums: List[int]):
        n = len(nums)
        self.root = self.build(nums, 0, n - 1)

    def build(self, nums, L, R):
        if L == R:
            return Node(L, R, nums[L])
        root = Node(L, R)
        m = (L + R) // 2
        root.left = self.build(nums, L, m)
        root.right = self.build(nums, m + 1, R)
        root.total = root.left.total + root.right.total
        return root

    def r_update(self, root, index, val):
        if root.L == root.R == index:
            root.total = val
            return

        m = (root.L + root.R) // 2
        if index <= m:
            self.r_update(root.left, index, val)
        elif index > m:
            self.r_update(root.right, index, val)
        root.total = root.left.total + root.right.total

    def update(self, index: int, val: int) -> None:
        self.r_update(self.root, index, val)

    def r_query(self, root, L, R):
        if root.L == L and root.R == R:
            return root.total
        m = (root.L + root.R) // 2
        if R <= m:
            return self.r_query(root.left, L, m)
        elif L > m:
            return self.r_query(root.right, m+1, R)
        else:
            return (
                    self.r_query(root.left, L, m) +
                    self.r_query(root.right, m+1, R)
                    )
        
    def query(self, L: int, R: int) -> int:
        return self.r_query(self.root, L, R)
