# Last updated: 28/11/2026, 5:37:40 p.m.
1class Solution:
2    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
3        f = [0] * (budget + 1)
4        mn = min(price for _, price in items)
5        for factor, price in items:
6            cnt = sum(
7                1 for other_factor, _ in items if other_factor % factor == 0
8            )
9            for j in range(budget, price - 1, -1):
10                if f[j - price] + cnt > f[j]:
11                    f[j] = f[j - price] + cnt
12        return max(f[j] + (budget - j) // mn for j in range(budget + 1))