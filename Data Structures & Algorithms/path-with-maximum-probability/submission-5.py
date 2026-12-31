class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        adj = {i: [] for i in range(n)}
        for i in range(len(edges)):
            adj[edges[i][0]].append([edges[i][1], succProb[i]])
            adj[edges[i][1]].append([edges[i][0], succProb[i]])
        
        max_heap = [[-1, start_node]]
        max_s = {i: 0 for i in adj}

        while max_heap:
            w, cur = heapq.heappop(max_heap)
            if max_s[cur] > 0:
                # if cur == end_node:
                #   return -w
                continue
            max_s[cur] = max(max_s[cur], -w)
            for n, wn in adj[cur]:
                heapq.heappush(max_heap, [wn * w, n])
        print(max_s)
        return max_s[end_node]