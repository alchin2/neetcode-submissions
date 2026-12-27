class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjacent = [[] for _ in range(n)]
        visit = [False] * n
        for start, end in edges:
            adjacent[start].append(end)
            adjacent[end].append(start)

        def dfs(n):
            for neighbor in adjacent[n]:
                if not visit[neighbor]:
                    visit[neighbor] = True
                    dfs(neighbor)

        res = 0
        for node in range(n):
            if not visit[node]:
                visit[node] = True
                dfs(node)
                res+=1
        return res
