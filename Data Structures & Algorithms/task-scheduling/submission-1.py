class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cnt = Counter(tasks)
        heap = [[-v, k] for k, v in cnt.items()]
        heapq.heapify(heap)
        cooldown = deque()
        timer = 0
        while heap or cooldown:
            if cooldown and timer == cooldown[0][1]:
                task, ctimer = cooldown.popleft()
                heapq.heappush(heap, [-cnt[task], task])
            if heap:
                rem, cur = heapq.heappop(heap)
                cnt[cur] -= 1
                if cnt[cur]:
                    cooldown.append([cur, n+timer+1])
            
            timer += 1

        return timer
