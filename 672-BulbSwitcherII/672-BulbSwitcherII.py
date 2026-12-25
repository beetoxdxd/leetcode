# Last updated: 25/12/2026, 5:18:42 p.m.
1class Solution:
2    def flipLights(self, n: int, presses: int) -> int:
3        bulbs = butt1 = (1 << n) - 1
4        butt2 = butt3 = butt4 = k = 0
5
6        for i in range(0, n):
7            if i % 2 == 0: butt3 |= 1 << i
8            else: butt2 |= 1 << i
9
10            if i == 3*k:
11                butt4 |= 1 << i
12                k += 1
13
14        statuses = set()
15        buttons = [butt1, butt2, butt3, butt4]
16
17        stack = [((1 << n) - 1, 0)]
18        visited = set(((1 << n) - 1, 0))
19
20        while stack:
21            status, press = stack.pop()
22
23            if press == presses:
24                statuses.add(status)
25                continue
26
27            for button in buttons:
28                new_status = status ^ button
29
30                if (new_status, press+1) in visited: continue
31
32                visited.add((new_status, press + 1))
33                stack.append((new_status, press + 1))
34
35        return len(statuses)