class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        def dist(p):
            return math.sqrt(
                (p[0]) ** 2 + (p[1]) ** 2 
            )
        
        min_heap = []
        res = []
        for p in points:
            heapq.heappush(min_heap, (dist(p), p))
            
        while len(res) < k:
            res.append(heapq.heappop(min_heap)[1])
        return res