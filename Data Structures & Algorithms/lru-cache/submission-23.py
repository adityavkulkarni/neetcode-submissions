class Node:
    def __init__(self, key, val):
        self.val = val
        self.key = key
        self.next = None
        self.prev = None

class LL:
    def __init__(self):
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        if node.prev and node.next:
            node.prev.next = node.next
            node.next.prev = node.prev
        node.next = None
        node.prev = None

    def add_tail(self, node):
        self.remove(node)

        self.tail.prev.next = node
        node.prev = self.tail.prev
        self.tail.prev = node
        node.next = self.tail

    def remove_head(self):
        rem = self.head.next
        self.remove(self.head.next)
        return rem
    
    def __str__(self):
        c = self.head
        lst = []
        while c:
            lst.append(str(c.val))
            c = c.next
        return "->".join(lst)

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.len = 0
        self.cache = {}
        self.ll = LL()

    def get(self, key: int) -> int:
        node = self.cache.get(key, None)
        if node:
            self.ll.add_tail(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:

        node = self.cache.get(key, None)
        if node:
            node.val = value
            self.ll.add_tail(node)
        else:
            node = Node(key, value)
            if self.len + 1 > self.capacity:
                to_rem = self.ll.remove_head()
                del self.cache[to_rem.key]
            self.ll.add_tail(node)
            self.cache[key] = node
            self.len += 1
        
