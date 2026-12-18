class Solution:
    def reverse(self, p, c):
        if c is None:
            return p
        if c.next is None:
            c.next = p
            p.next = None
            return c
        head = self.reverse(c, c.next)
        c.next = p
        p.next = None
        # print(f"return: {head.val}")
        return head
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head.next is None or head.next.next is None:
            return head
        slow = head
        fast = head
        prev = head
        while fast and fast.next:
            # if slow != head:
            #    prev = prev.next
            slow = slow.next
            fast = fast.next.next
        # prev.next = None
        rev_mid = self.reverse(slow.next, slow.next.next)
        slow.next = None
        rev_cur = rev_mid
        cur = head
        while rev_cur:
            tmp = cur.next
            tmp2 = rev_cur.next
            cur.next = rev_cur
            rev_cur.next = tmp
            cur = tmp
            rev_cur = tmp2
        # return head