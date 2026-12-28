# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        l_half = slow.next
        slow.next = None

        cur = l_half
        prev = None
        while cur:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp
        second = prev
        first = head

        while second:
            tmp1 = first.next
            tmp2 = second.next

            first.next = second
            second.next = tmp1

            first = tmp1
            second = tmp2
        return


        # Stack
        tail = head
        stack = []
        while tail:
            stack.append(tail)
            tail = tail.next
        
        cur = head
        for i in range(len(stack)//2):
            nxt = cur.next
            last = stack.pop()
            last.next = nxt
            cur.next = last
            cur = nxt
        cur.next = None

