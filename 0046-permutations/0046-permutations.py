"""LeetCode #46: https://leetcode.com/problems/permutations/

Fix one position at a time by swapping in each unused value. Undo each swap after recursion. O(n·n!) time and O(n) extra space excluding output.
"""
class Solution:
    def permute(self, nums):
        out = []
        def visit(i):
            if i == len(nums):
                out.append(nums[:])
                return
            for j in range(i, len(nums)):
                nums[i], nums[j] = nums[j], nums[i]
                visit(i + 1)
                nums[i], nums[j] = nums[j], nums[i]
        visit(0)
        return out
