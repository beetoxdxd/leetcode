# Last updated: 29/11/2026, 4:01:20 p.m.
1# Union-find template
2class UnionFind:
3    def __init__(self, n: int):
4        self.parent = list(range(n))
5        self.size = [1] * n
6        self.n = n
7        # Current number of connected components
8        self.setCount = n
9
10    def findset(self, x: int) -> int:
11        if self.parent[x] == x:
12            return x
13        self.parent[x] = self.findset(self.parent[x])
14        return self.parent[x]
15
16    def unite(self, x: int, y: int) -> bool:
17        x, y = self.findset(x), self.findset(y)
18        if x == y:
19            return False
20        if self.size[x] < self.size[y]:
21            x, y = y, x
22        self.parent[y] = x
23        self.size[x] += self.size[y]
24        self.setCount -= 1
25        return True
26
27    def connected(self, x: int, y: int) -> bool:
28        x, y = self.findset(x), self.findset(y)
29        return x == y
30
31
32class Solution:
33    def friendRequests(
34        self, n: int, restrictions: List[List[int]], requests: List[List[int]]
35    ) -> List[bool]:
36        uf = UnionFind(n)
37        ans = list()
38
39        for req in requests:
40            x, y = uf.findset(req[0]), uf.findset(req[1])
41            if x != y:
42                check = True
43                for res in restrictions:
44                    u, v = uf.findset(res[0]), uf.findset(res[1])
45                    if (x == u and y == v) or (x == v and y == u):
46                        check = False
47                        break
48                if check:
49                    ans.append(True)
50                    uf.unite(x, y)
51                else:
52                    ans.append(False)
53            else:
54                ans.append(True)
55
56        return ans