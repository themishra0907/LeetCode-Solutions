"""LeetCode #27: https://leetcode.com/problems/remove-element/

Compact the kept values into the front of the array with a write pointer. O(n) time and O(1) extra space.
"""
class Solution:
    def removeElement(self, nums, val):
        write = 0
        for value in nums:
            if value != val:
                nums[write] = value
                write += 1
        return write
