class Node:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class Q:
    def __init__(self):
        self.head = None
        self.tail = None

    def enqueue(self, node: Node):
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node

    def dequeue(self):
        if self.head is None:
            return None
        result = self.head
        self.head = self.head.next
        if self.head:
            self.head.prev = None
        return result

    def remove(self, node):
        if self.head == node:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
        elif self.tail == node:
            self.tail = self.tail.prev
            self.tail.next = None
        else:
            prev = node.prev
            next = node.next
            prev.next = next
            next.prev = prev
        return node

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.Q = Q()
        self.len = 0

    def get(self, key: int) -> int:
        if key in self.cache:
            cur = self.Q.remove(self.cache[key])
            self.Q.enqueue(cur)
            return cur.value
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if self.len == self.capacity:
            r = self.Q.dequeue()
            self.cache.pop(r.key)
            self.len -= 1
        if key in self.cache:
            cur = self.Q.remove(self.cache[key])
            cur.value = value
        else:
            cur = Node(key, value)
        self.Q.enqueue(cur)
        self.len += 1
        self.cache[key] = cur