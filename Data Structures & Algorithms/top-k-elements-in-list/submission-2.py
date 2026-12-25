class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []

        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1

        for n in freq.keys():
            heapq.heappush(heap, (freq[n], n))     
            if len(heap) > k:
                heapq.heappop(heap)

        res = []
        for _ in range(k):
            res.append(heapq.heappop(heap)[1])
        return res