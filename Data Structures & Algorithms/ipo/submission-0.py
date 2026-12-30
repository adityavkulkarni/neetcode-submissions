class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        min_heap_cap = [(c, p) for c, p in zip(capital, profits)]
        heapq.heapify(min_heap_cap)
        max_heap_pro = []


        for _ in range(k):
            while min_heap_cap and min_heap_cap[0][0] <= w:
                c, p = heapq.heappop(min_heap_cap)
                heapq.heappush(max_heap_pro, -p)
            if not max_heap_pro:
                break
            w += -heapq.heappop(max_heap_pro)
        return w

        