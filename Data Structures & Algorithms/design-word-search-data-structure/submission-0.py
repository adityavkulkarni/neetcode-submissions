class Node:
    def __init__(self):
        self.children = dict()
        self.end = False

class WordDictionary:
    def __init__(self):
        self.head = Node()

    def addWord(self, word: str) -> None:
        cur = self.head
        for c in word:
            if c not in cur.children:
                cur.children[c] = Node()
            cur = cur.children[c]
        cur.end = True

    def rec_search(self, root, word):
        if len(word) == 0:
            return root.end
        if word[0] == '.':
            for c in root.children:
                if self.rec_search(root.children[c], word[1:]):
                    return True
            return False
        elif word[0] not in root.children:
            return False
        else:
            return self.rec_search(root.children[word[0]], word[1:])

    def search(self, word: str) -> bool:
        return self.rec_search(self.head, word)