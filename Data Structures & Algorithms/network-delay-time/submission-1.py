class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {i: [] for i in range(1, n+1)}
        shortest = {i: -1 for i in range(1, n+1)}
        for edge in times:
            adj[edge[0]].append([edge[1], edge[2]])
        
        heap = [[0, k]]
        
        while heap:
            w, cur = heapq.heappop(heap)
            if shortest[cur] != -1:
                continue
            shortest[cur] = w
            for n, wn in adj[cur]:
                heapq.heappush(heap, [w+wn, n])
        # print(shortest)
        min_time = max(shortest.values())
        return min_time if min(shortest.values()) > -1 else -1