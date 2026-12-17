"""LeetCode #34: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

Binary-search the boundaries immediately before and after the target's occurrences. O(log n) time and O(1) extra space.
"""
from bisect import bisect_left, bisect_right

class Solution:
    def searchRange(self, nums, target):
        first = bisect_left(nums, target)
        if first == len(nums) or nums[first] != target:
            return [-1, -1]
        return [first, bisect_right(nums, target) - 1]
