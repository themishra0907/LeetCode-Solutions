"""LeetCode #35: https://leetcode.com/problems/search-insert-position/

Find the first index whose value is at least the target. That is either its current position or where it should be inserted. O(log n) time and O(1) extra space.
"""
from bisect import bisect_left

class Solution:
    def searchInsert(self, nums, target):
        return bisect_left(nums, target)
