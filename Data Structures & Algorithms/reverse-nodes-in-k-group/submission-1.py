class Solution:
    def get_k_k_1(self, head, k):
        k_1 = head
        k_node = head
        i = 0
        while i < k and k_1:
            if i:
                k_node = k_node.next
            k_1 = k_1.next
            i += 1
        return k_node, k_1, i
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        ch = head
        iter = 0
        k_prev = None
        k_node, k_1, i = self.get_k_k_1(head, k)
        while k_1 or i >= k:
            cur = ch
            prev = None
            while cur != k_1:
                tmp = cur.next
                cur.next = prev
                prev = cur
                cur = tmp
            if k_prev:
                k_prev.next = k_node
            k_prev = ch
            ch.next = k_1
            ch = k_1
            if iter == 0:
                head = k_node
            k_node, k_1, i = self.get_k_k_1(k_1, k)
            iter += 1
        return head