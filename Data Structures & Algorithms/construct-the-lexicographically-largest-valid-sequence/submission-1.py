class Solution:
    def constructDistancedSequence(self, n: int) -> List[int]:
        res = [0 for _ in range(2*n-1)]
        arr = list(range(n, 0, -1))
        ans = None

        def ltoi(l):
            return int("".join(map(str, l)))

        def dfs(i, avail):
            nonlocal ans
            if ans is not None or (ans is not None and ltoi(res) > ltoi(ans)): 
                return
            if i == len(res):
                ans = res.copy()
                return 
            if res[i] != 0 :
                dfs(i+1, avail)
                return
            for place in avail: #csorted(avail, reverse=True):
                
                if i+place < len(res) and res[i+place] == 0:
                    avail.remove(place)
                    res[i] = place
                    res[i+place] = place
                    dfs(i+1, avail)
                    avail.append(place)
                    res[i] = 0
                    res[i+place] = 0
                elif place == 1:
                    avail.remove(place)
                    res[i] = place
                    dfs(i+1, avail)
                    avail.append(place)
                    res[i] = 0

        dfs(0, arr)
        return ans
