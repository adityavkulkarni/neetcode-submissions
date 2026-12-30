"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None: return None
        start = node
        seen = set()
        Q = deque()
        
        # new_start = Node(start.val)
        new_map = dict()
        # seen.add(start)
        Q.append(start)

        while Q:
            for _ in range(len(Q)):
                node = Q.popleft()
                if node not in seen:
                    seen.add(node)
                    new_node = new_map.get(node.val, Node(node.val))
                    new_map[node.val] = new_node
                    for n in node.neighbors:
                        new_n = new_map.get(n.val, Node(n.val))
                        new_node.neighbors.append(new_n)
                        new_map[new_n.val] = new_n
                        
                        if n not in seen:
                            Q.append(n) 
        return new_map[start.val]
                        

