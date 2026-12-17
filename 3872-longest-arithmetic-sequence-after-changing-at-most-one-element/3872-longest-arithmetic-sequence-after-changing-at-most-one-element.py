"""LeetCode 3872: Longest Arithmetic Sequence After Changing At Most One Element.

Problem: https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
Accepted in Python 3 (911/911 tests).

Compute the arithmetic run ending at each index and the run starting there.
A replacement at either end can extend any run that has a neighbor to replace.
For an interior replacement, the unchanged neighbors uniquely determine the
common difference: half their gap. An odd gap cannot be bridged with an integer.
For an even gap, join the matching run on each side; a nonmatching run
contributes only its nearest neighbor.

Time: O(n). Extra space: O(n).
"""

from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        left, right = [1] * n, [1] * n
        for i in range(1, n):
            left[i] = left[i - 1] + 1 if i > 1 and nums[i] - nums[i-1] == nums[i-1] - nums[i-2] else 2
        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] + 1 if i + 2 < n and nums[i+1] - nums[i] == nums[i+2] - nums[i+1] else 2
        best = max(max(left[:-1]), max(right[1:])) + 1
        for i in range(1, n - 1):
            span = nums[i+1] - nums[i-1]
            if span % 2:
                continue
            step = span // 2
            a = left[i-1] if i >= 2 and nums[i-1] - nums[i-2] == step else 1
            b = right[i+1] if i + 2 < n and nums[i+2] - nums[i+1] == step else 1
            best = max(best, a + 1 + b)
        return best
