class Node:
    def __init__(self, val):
        self.val = val
        self.nxt = None

class MyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        i = 0
        cur = self.head
        while i < index:
            i += 1
            cur = cur.nxt
        return cur.val
        return -1

    def addAtHead(self, val: int) -> None:
        node = Node(val)
        if not self.head:
            self.head = node
        else:
            node.nxt = self.head
            self.head = node
        self.size += 1


    def addAtTail(self, val: int) -> None:
        node = Node(val)
        if not self.head:
            self.head = node
        else:
            cur = self.head
            while cur.nxt != None:
                cur = cur.nxt
            cur.nxt = node
        self.size += 1
        

    def addAtIndex(self, index: int, val: int) -> None:
        if self.size < index: return
        if not self.head or index == 0:
            self.addAtHead(val)
        elif index == self.size:
            self.addAtTail(val)
        else:
            i = 1
            node = Node(val)
            cur = self.head.nxt
            prev = self.head
            while i < index :
                i += 1
                cur = cur.nxt
                prev = prev.nxt
            node.nxt = cur
            prev.nxt = node
            self.size += 1
        

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index > self.size-1: return
        if self.size:
            if index == 0:
                self.size -= 1
                self.head = self.head.nxt
                return
            i = 1
            cur = self.head.nxt
            prev = self.head
            while i < index:
                cur = cur.nxt
                prev = prev.nxt
                i += 1
            prev.nxt = cur.nxt
            self.size -= 1
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)