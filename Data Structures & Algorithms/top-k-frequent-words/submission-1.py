class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        heap = []
        cnt = OrderedDict()
        for word in words:
            cnt[word] = cnt.get(word, 0) + 1
        for word in cnt:
            heapq.heappush(heap, (-cnt[word], word))
            #print(heap)
        res = [heapq.heappop(heap)[1] for _ in range(k)]
        return res