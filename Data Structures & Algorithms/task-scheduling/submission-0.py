class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cnt = Counter(tasks)
        heap = []
        # cooldown = {task: 0 for task in cnt}
        cooldown = deque()
        for task in cnt:
            heapq.heappush(heap, (-cnt[task], task))
        # print(heap)
        def check_in_cooldown(task):
            for c in cooldown:
                if c[0] == task:
                    return True
            return False
        timer = 0
        while heap or cooldown:
            if cooldown and cooldown[0][1] == timer:
                avail = cooldown.popleft()[0]
                heapq.heappush(heap, (-cnt[avail], avail))
            # if not check_in_cooldown(heap[0][1]):
            if heap:
                rem, task = heapq.heappop(heap)
                cnt[task] -= 1
                if cnt[task]:
                    # heapq.heappush(heap, (-cnt[task, task]))
                    cooldown.append((task, timer + n +1))
                
            timer += 1
        return timer
