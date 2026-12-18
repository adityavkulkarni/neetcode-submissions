# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def merge(self, sl, sr):
        l = 0
        r = 0
        res = []
        while l < len(sl) and r < len(sr):
            if sl[l].key <= sr[r].key:
                res.append(sl[l])
                l += 1
            else:
                res.append(sr[r])
                r += 1
        while l < len(sl):
            res.append(sl[l])
            l += 1
        while r < len(sr):
            res.append(sr[r])
            r += 1
        return res
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        if len(pairs) <= 1: return pairs
        mid = len(pairs) // 2
        sl = self.mergeSort(pairs[:mid])
        sr = self.mergeSort(pairs[mid:])
        return self.merge(sl, sr)