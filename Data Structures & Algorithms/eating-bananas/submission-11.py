class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles = sorted(piles)
        l = 1
        r = max(piles)
        def check(k):
            total = 0
            for pile in piles:
                if k < pile:
                    total += (pile // k)  + 1 if pile % k else pile // k
                else:
                    total += 1
            if total > h: return False
            return True
        while l <= r:
            mid = (l + r) // 2
            if check(mid): r = mid - 1
            else: l = mid + 1
        return l