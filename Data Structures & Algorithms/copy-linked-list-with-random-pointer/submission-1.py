class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None:
            return None
        copy_head = Node(head.val)
        cur = head
        copy_cur = copy_head
        r_map = {head.val: copy_head}
        while cur.next:
            r_map[cur.val] = copy_cur
            copy_cur.next = Node(cur.next.val)
            cur = cur.next
            copy_cur = copy_cur.next
        r_map[cur.val] = copy_cur

        cur = head
        copy_cur = copy_head
        while cur.next:
            if cur.random:
                r = r_map.get(cur.random.val, None)
            else:
                r = None
            copy_cur.random = r
            copy_cur = copy_cur.next
            cur = cur.next
        if cur.random:
            copy_cur.random = r_map[cur.random.val]
        return copy_head