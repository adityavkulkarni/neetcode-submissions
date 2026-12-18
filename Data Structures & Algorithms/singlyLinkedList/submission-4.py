class Node:
    def __init__(self, n):
        self.val = n
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def get(self, index: int) -> int:
        i = 0
        cur = self.head
        while cur is not None:
            if i == index:
                return cur.val
            cur = cur.next
            i += 1
        return -1

    def insertHead(self, val: int) -> None:
        cur = Node(val)
        if self.head is None:
            self.head = cur
            self.tail = self.head
        else:
            cur.next = self.head
            self.head = cur

    def insertTail(self, val: int) -> None:
        cur = Node(val)
        if self.tail is None:
            self.tail = cur
            self.head = cur
        else:
            self.tail.next = cur
            self.tail = cur

    def remove(self, index: int) -> bool:
        if index == 0 and self.head:
            self.head = self.head.next
            return True
        elif self.head is None:
            return False
        i = 1
        cur = self.head.next
        prev = self.head
        while cur is not None:
            if i == index:
                if cur == self.tail:
                    self.tail = prev
                prev.next = cur.next
                return True
            cur = cur.next
            prev = prev.next
            i += 1
        return False

    def getValues(self) -> List[int]:
        arr = []
        cur = self.head
        while cur is not None:
            arr.append(cur.val)
            cur = cur.next
        return arr