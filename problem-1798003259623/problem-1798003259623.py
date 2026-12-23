# Last updated: 22/12/2026, 11:20:59 p.m.
1class Solution:
2    def appealSum(self, s: str) -> int:
3        last = [-1] * 26
4        n = len(s)
5        ans = 0
6        for i in range(n):
7            c = ord(s[i]) - ord("a")
8            ans += (i - last[c]) * (n - i)
9            last[c] = i
10        return ans