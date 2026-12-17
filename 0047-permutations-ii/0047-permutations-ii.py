"""LeetCode #47: https://leetcode.com/problems/permutations-ii/

Group equal values by sorting. When multiple identical copies are unused, choose only the first to avoid duplicating a branch. O(n·n!) worst-case time and O(n) extra space excluding output.
"""
class Solution:
    def permuteUnique(self, nums):
        nums.sort()
        out, path = [], []
        used = [False] * len(nums)
        def visit():
            if len(path) == len(nums):
                out.append(path[:])
                return
            for i, x in enumerate(nums):
                if used[i] or (i > 0 and nums[i - 1] == x and not used[i - 1]):
                    continue
                path.append(x)
                used[i] = True
                visit()
                path.pop()
                used[i] = False
        visit()
        return out
