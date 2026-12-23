class Node:
    def __init__(self):
        self.children = {}
        self.eow = False

class WordDictionary:
    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = Node()
            cur = cur.children[c]
        cur.eow = True

    def search(self, word: str, cur=None) -> bool:
        cur = self.root if cur is None else cur
        for i in range(len(word)):
            c = word[i]
            if c != '.' and c not in cur.children:
                return False
            elif c in cur.children:
                cur = cur.children[c]
            elif c == '.' and i < len(word):
                for child in cur.children.values():
                    if self.search(word[i+1:], child):
                        return True
                return False
        return cur.eow
