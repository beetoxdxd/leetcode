# Last updated: 21/12/2026, 10:55:38 p.m.
1class Solution:
2    def minDeletion(self, s: str, k: int) -> int:
3        abc = Counter(s)
4        unique = len(abc)
5        ans = 0
6
7        for key, value in reversed(abc.most_common()):
8            if unique <= k: break
9
10            ans += value
11            unique -= 1
12
13        return ans