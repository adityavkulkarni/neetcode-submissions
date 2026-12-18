class Node:
    def __init__(self):
        self.children = dict()
        self.end = False


class PrefixTree:
    def __init__(self):
        self.head = Node()

    def insert(self, word: str) -> None:
        cur = self.head
        for c in word:
            if c not in cur.children:
                cur.children[c] = Node()
            cur = cur.children[c]
        cur.end = True

    def rec_search(self, root, word):
        if len(word) == 0:
            return root.end
        if word[0] not in root.children:
            return False
        return self.rec_search(root.children[word[0]], word[1:])

    def search(self, word: str) -> bool:
        return self.rec_search(self.head, word)
        """cur = self.head
        for c in word:
            if c not in cur.children:
                return False
            cur = cur.children[c]
        return cur.end """

    def startsWith(self, prefix: str) -> bool:
        cur = self.head
        for c in prefix:
            if c not in cur.children:
                return False
            cur = cur.children[c]
        return True