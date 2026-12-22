# Last updated: 21/12/2026, 10:41:37 p.m.
1class Solution:
2    def minDeletion(self, s: str, k: int) -> int:
3        abc = [0] * 26
4        unique = 0
5
6        for char in s:
7            x = ord(char) - 97
8            if abc[x] == 0: unique += 1
9            abc[x] += 1
10            
11        abc.sort(reverse = True)
12        ans = 0
13
14        while abc and unique > k:
15            x = abc.pop()
16            if x == 0: continue
17
18            unique -= 1
19            ans += x
20
21        return ans