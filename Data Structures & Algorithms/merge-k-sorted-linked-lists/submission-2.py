# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def merge2Lists(self, a, b):
        res = None
        if a is None and b is None: return res
        if a is None: return b
        if b is None: return a
        if a.val < b.val:
            res = ListNode(a.val)
            a = a.next
        else:
            res = ListNode(b.val)
            b = b.next
        while a is not None and b is not None:
            cur = res
            while cur.next is not None:
                cur = cur.next
            if a.val < b.val:
                cur.next = ListNode(a.val)
                a = a.next
            else:
                cur.next = ListNode(b.val)
                b = b.next
            cur = cur.next

        while a is not None:
            cur.next = ListNode(a.val)
            cur = cur.next
            a = a.next
        while b is not None:
            cur.next = ListNode(b.val)
            cur = cur.next
            b = b.next
        return res

    def mergeKLists(self, lists):
        if lists is None or len(lists) < 1: return None
        if len(lists) == 1:
            return lists[0]
        mid = len(lists) // 2
        L = self.mergeKLists(lists[:mid])
        R = self.mergeKLists(lists[mid:])
        return self.merge2Lists(L, R)

'''
class Solution:
    def get_min_index(self, a):
        # m = 0
        # for i in range(len(a) - 1):
        return a.index(min(a, key=lambda x: x.val if x is not None else 2**31 + 1))

    def mergeKLists(self, lists):
        if len(lists) == 0: return None
        index = [0] * len(lists)
        k = 0
        res = None
        while(
            any(l is not None for l in lists)
            ):
            cur_list = []
            for i in range(len(lists)):
                cur_list.append(lists[i])
            i = self.get_min_index(cur_list)
            if res is None:
                res = ListNode(lists[i].val)
            else:
                cur = res
                while cur.next is not None:
                    cur = cur.next
                cur.next = ListNode(lists[i].val)
            k += 1
            lists[i] = lists[i].next
        for i in range(len(lists)):
            while lists[i] is not None:
                cur = res
                while cur.next is not None:
                    cur = cur.next
                cur.next = ListNode(lists[i].val)
                lists[i] = lists[i].next
                k += 1
        return res

class Solution:
    def get_min_index(self, a):
        return a.index(min(a))
    def mergeKLists(self, lists):
        index = [0] * len(lists)
        k = 0
        res = [-1] * sum([len(l) for l in lists])
        while(all(index[ind] < len(lists[ind]) for ind in range(len(index)))):
            cur_list = []
            for i in range(len(lists)):
                if index[i] < len(lists[i]):
                    cur_list.append(lists[i][index[i]])
            i = self.get_min_index(cur_list)
            if index[i] < len(lists[i]):
                res[k] = lists[i][index[i]]
                k += 1
                index[i] += 1
        for i in range(len(lists)):
            while index[i] < len(lists[i]):
                res[k] = lists[i][index[i]]
                k += 1
                index[i] += 1
        return res
'''