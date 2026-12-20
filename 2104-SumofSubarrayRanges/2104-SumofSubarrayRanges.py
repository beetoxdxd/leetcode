# Last updated: 20/12/2026, 1:08:24 a.m.
1class Solution:
2    def subArrayRanges(self, nums: list[int]) -> int:
3        n = len(nums)
4        ans = 0
5
6        for i in range(n):
7            maxx = minn = nums[i]
8
9            for j in range(i+1, n):
10                if nums[j] > maxx: maxx = nums[j]
11                elif nums[j] < minn: minn = nums[j]
12
13                ans += maxx - minn
14
15        return ans