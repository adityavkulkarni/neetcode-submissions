class Node:
    def __init__(self):
        self.children = {}
        self.eow = False
class Trie:
    def __init__(self):
        self.root = Node()
    
    def insert(self, word):
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = Node()
            cur = cur.children[c]
        cur.eow = True
    
    def check(self, pre):
        cur = self.root
        for c in pre:
            if c not in cur.children:
                return False
            cur = cur.children[c]
        return True

    def search(self, word):
        cur = self.root
        for c in word:
            if c not in cur.children:
                return False
            cur = cur.children[c]
        return cur.eow

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie()
        for word in words:
            trie.insert(word)
        
        R = len(board)
        C = len(board[0])
        res = set()
        seen = set()
        used = set()
        def dfs(r, c, cur):
            if r >= R or c >= C or r < 0 or c < 0:
                return
            
            if trie.search(cur):
                res.add(cur)
            
            for nr, nc in [(r+1, c), (r-1, c), (r, c+1), (r, c-1)]:
                if (nr in range(R) and 
                nc in range(C) and 
                (nr, nc) not in seen and 
                trie.check(cur+board[nr][nc])):
                    seen.add((nr, nc))
                    dfs(nr, nc, cur+board[nr][nc])
                    seen.remove((nr, nc))

        for r in range(R):
            for c in range(C):
                if trie.check(board[r][c]):
                    seen.add((r,c ))
                    dfs(r, c, board[r][c])
                    seen.remove((r,c ))
        return list(res)
        