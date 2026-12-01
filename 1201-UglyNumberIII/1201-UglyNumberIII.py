# Last updated: 30/11/2026, 10:13:18 p.m.
1class Solution:
2    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
3        # Precompute four LCMs so each evaluation of f(x) takes O(1) time.
4        lab = math.lcm(a, b)
5        lac = math.lcm(a, c)
6        lbc = math.lcm(b, c)
7        labc = math.lcm(lab, c)
8
9        # Inclusion-exclusion: count the ugly numbers in [1, x].
10        def countUgly(x: int) -> int:
11            return (
12                x // a
13                + x // b
14                + x // c
15                - x // lab
16                - x // lac
17                - x // lbc
18                + x // labc
19            )
20
21        # Binary search for the smallest x with f(x) >= n, the n-th ugly number.
22        lo, hi = 1, 2 * 10**9
23        while lo < hi:
24            mid = (lo + hi) // 2
25            if countUgly(mid) >= n:
26                hi = mid
27            else:
28                lo = mid + 1
29        return lo