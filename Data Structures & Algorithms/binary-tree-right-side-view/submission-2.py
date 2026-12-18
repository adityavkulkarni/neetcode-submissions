class Solution:
    def rightSideView(self, root):
        Q = []
        res = []
        if root:
            Q.append([root])
        while Q:
            cur_level = Q.pop(0)
            level_res = []
            level = []
            res.append(cur_level[-1].val)
            for node in cur_level:
                level_res.append(node.val)
                if node.left:
                    level.append(node.left)
                if node.right:
                    level.append(node.right)
            if level:
                Q.append(level)
        return res