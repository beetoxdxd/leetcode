# Last updated: 29/11/2026, 11:31:20 p.m.
1class Solution:
2    def findMirrorException(self, nums: list[int]) -> int:
3        nums = set(nums)
4
5        for num in nums:
6            rev = 0
7            aux = num
8
9            while num:
10                rev = (rev*10) + (num % 10)
11                num //= 10
12
13            if rev not in nums: return aux
14
15        return -1