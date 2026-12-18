class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {i: [] for i in range(1, n+1)}
        for s, d, w in times:
            adj[s].append((d, w))

        res = {i: -1 for i in range(1, n+1)}
        heap = [(0, k)]

        while heap:
            c_d, c_n = heapq.heappop(heap)
            if res[c_n] == -1:
                res[c_n] = c_d
                for neighbor, d in adj[c_n]:
                    if res[neighbor] == -1:
                        heapq.heappush(heap, (d + c_d, neighbor))
        time = list(res.values())
        print(res)
        if -1 in time:
            return -1
        return max(time)