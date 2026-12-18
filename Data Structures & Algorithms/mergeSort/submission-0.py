# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def merge(self, L, R):
        i = 0
        j = 0
        k = 0
        res = [-1] * (len(L) + len(R))
        while i < len(L) and j < len(R):
            if L[i].key <= R[j].key:
                res[k] = L[i]
                i += 1
            else:
                res[k] = R[j]
                j += 1
            k += 1
        while i < len(L):
            res[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            res[k] = R[j]
            j += 1
            k += 1
        return res

    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        if len(pairs) <= 1:
            return pairs
        mid = len(pairs) // 2
        L = self.mergeSort(pairs[0:mid])
        R = self.mergeSort(pairs[mid:len(pairs)])
        return self.merge(L, R)
