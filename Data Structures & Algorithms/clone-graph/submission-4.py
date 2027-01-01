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
        new_map = dict()

        Q.append(start)

        while Q:
            for _ in range(len(Q)):
                cur = Q.popleft()
                if cur in seen:
                    continue
                new_node = new_map.get(cur, Node(cur.val))
                new_map[cur] = new_node

                seen.add(cur)
                for n in cur.neighbors:
                    nn_node = new_map.get(n, Node(n.val))
                    new_map[n] = nn_node
                    new_node.neighbors.append(nn_node)
                    Q.append(n)
                
        return new_map[start]
                        

