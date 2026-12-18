class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        res = []
        cnt = {c: 0 for c in tiles}
        for c in tiles:
            cnt[c] += 1
        
        def dfs(cur):
            if len(cur):
                res.append(cur[::])
                
            
            for c in cnt:
                if cnt[c]:
                    cur.append(c)
                    cnt[c] -= 1
                    dfs(cur)
                    cur.pop()
                    cnt[c] += 1
        dfs([])
        print(res)
        return len(res)
        
