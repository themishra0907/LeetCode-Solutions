"""LeetCode #11: https://leetcode.com/problems/container-with-most-water/

Start with the widest container and discard its shorter endpoint each step. O(n) time and O(1) extra space.
"""
from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        best = 0
        while l < r:
            best = max(best, (r-l) * min(height[l], height[r]))
            if height[l] <= height[r]:
                l += 1
            else:
                r -= 1
        return best
