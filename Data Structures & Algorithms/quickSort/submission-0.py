# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def partition(self, a, s, e, p):
        slow = s
        for i in range(s, e):
            if a[i].key < a[p].key:
                a[i], a[slow] = a[slow], a[i]
                slow += 1
        a[p], a[slow] = a[slow], a[p]
        return slow

    def QS(self, a, s, e):
        if (e-s+1 <= 1): return a
        pivot = self.partition(a=a, s=s, e=e, p=e)
        self.QS(a, s, pivot-1)
        self.QS(a, pivot+1, e)
        return a

    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.QS(pairs, 0, len(pairs)-1)
