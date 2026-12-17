"""LeetCode #41: https://leetcode.com/problems/first-missing-positive/

Place each in-range x at index x−1. Each successful swap fixes a slot; the first mismatch gives the missing number. O(n) time and O(1) space.
"""
class Solution:
    def firstMissingPositive(self, nums):
        n = len(nums)
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i]-1] != nums[i]:
                j = nums[i] - 1
                nums[i], nums[j] = nums[j], nums[i]
        for i,v in enumerate(nums,1):
            if i != v:
                return i
        return n + 1
