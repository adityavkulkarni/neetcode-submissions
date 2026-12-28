class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        cur_rate = max(piles)

        def get_time(rate):
            p = piles.copy()
            t = 0
            for c in p:
                t += math.ceil(c / rate)
            # print(f"cur_rate: {rate} time: {t}")
            return t
        l = 1
        r = cur_rate

        while l <= r:
            m = (l+r) // 2
            if get_time(m) <= h:
                cur_rate = min(m, cur_rate)
                r = m - 1
            else:
                l = m + 1
            
        return cur_rate

        
