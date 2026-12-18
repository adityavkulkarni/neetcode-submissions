class Node:
    def __init__(self, v):
        self.val = v
        self.next = None
        self.prev = None


class Deque:
    def __init__(self):
        self.head = None
        self.tail = None

    def isEmpty(self) -> bool:
        return self.head is None

    def append(self, value: int) -> None:
        if self.head is None:
            self.head = Node(value)
            self.tail = self.head
        else:
            cur = Node(value)
            self.tail.next = cur
            cur.prev = self.tail
            self.tail = cur

    def appendleft(self, value: int) -> None:
        if self.head is None:
            self.head = Node(value)
            self.tail = self.head
        else:
            cur = Node(value)
            cur.next = self.head
            self.head.prev = cur
            self.head = cur

    def pop(self) -> int:
        if self.head is None:
            return -1
        cur = self.tail
        if self.head == self.tail:
            self.head = None
            self.tail = None
            return cur.val
        self.tail = self.tail.prev
        self.tail.next = None
        return cur.val

    def popleft(self) -> int:
        if self.head is None:
            return -1
        cur = self.head
        if self.head == self.tail:
            self.head = None
            self.tail = None
            return cur.val
        self.head = self.head.next
        self.head.prev = None
        return cur.val


