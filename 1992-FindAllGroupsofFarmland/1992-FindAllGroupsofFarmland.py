# Last updated: 14/12/2026, 11:03:53 p.m.
1class Solution:
2    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
3        m, n = len(land), len(land[0])
4        visited = [[False] * n for _ in range(m)]
5        ans = []
6
7        for i in range(m):
8            for j in range(n):
9                if visited[i][j] or land[i][j] == 0: continue
10
11                farmland = deque([(i, j)])
12                visited[i][j] = True
13
14                while farmland:
15                    x, y = farmland.popleft()
16
17                    if x+1 < m and land[x+1][y] and not visited[x+1][y]:
18                        farmland.append([x+1, y])
19                        visited[x+1][y] = True
20
21                    if y+1 < n and land[x][y+1] and not visited[x][y+1]:
22                        farmland.append([x, y+1])
23                        visited[x][y+1] = True
24                
25                ans.append([i, j, x, y])
26
27        return ans