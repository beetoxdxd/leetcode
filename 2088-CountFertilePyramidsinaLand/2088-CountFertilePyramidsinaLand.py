# Last updated: 13/12/2026, 6:23:47 p.m.
1class Solution:
2    def countPyramids(self, grid: List[List[int]]) -> int:
3        m, n = len(grid), len(grid[0])
4        f = [[0] * n for _ in range(m)]
5        ans = 0
6
7        # Upright pyramids
8        for i in range(m - 1, -1, -1):
9            for j in range(n):
10                if grid[i][j] == 0:
11                    f[i][j] = -1
12                elif i == m - 1 or j == 0 or j == n - 1:
13                    f[i][j] = 0
14                else:
15                    f[i][j] = (
16                        min(f[i + 1][j - 1], f[i + 1][j], f[i + 1][j + 1]) + 1
17                    )
18                    ans += f[i][j]
19
20        # Inverse pyramids
21        for i in range(m):
22            for j in range(n):
23                if grid[i][j] == 0:
24                    f[i][j] = -1
25                elif i == 0 or j == 0 or j == n - 1:
26                    f[i][j] = 0
27                else:
28                    f[i][j] = (
29                        min(f[i - 1][j - 1], f[i - 1][j], f[i - 1][j + 1]) + 1
30                    )
31                    ans += f[i][j]
32
33        return ans