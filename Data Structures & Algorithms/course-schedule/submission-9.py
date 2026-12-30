class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i: [] for i in range(numCourses)}
        in_degree = {i: 0 for i in range(numCourses)}
        for edge in prerequisites:
            adj[edge[0]].append(edge[1])
            in_degree[edge[1]] += 1
        print(adj)
        print(in_degree)
        seen = set()

        def dfs(to_do):
            if to_do in seen:
                return
            unlocked = adj[to_do]
            seen.add(to_do)
            for course in unlocked:
                in_degree[course] -= 1
                if in_degree[course] == 0:
                    dfs(course)
            
        for course in in_degree:
            if in_degree[course] == 0:
                dfs(course)
        
        for course in in_degree:
            if in_degree[course]:
                return False
        return True