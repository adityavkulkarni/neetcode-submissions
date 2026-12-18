class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        adj = {i: [] for i in range(n)}
        for i in range(len(edges)):
            adj[edges[i][0]].append((edges[i][1], succProb[i]))
            adj[edges[i][1]].append((edges[i][0], succProb[i]))
        res = {i: 0 for i in range(n)}
        heap = [(-1, start_node)]

        while heap:
            c_d, c_n = heapq.heappop(heap)
            c_d = -1 * c_d
            if res[c_n] == 0:
                res[c_n] = c_d
                for neighbor, d in adj[c_n]:
                    if res[neighbor] == 0:
                        heapq.heappush(heap, (-1 * d * c_d, neighbor))
        print(res)
        return res[end_node]