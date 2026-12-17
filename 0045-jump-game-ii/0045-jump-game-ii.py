"""LeetCode #45: https://leetcode.com/problems/jump-game-ii/

Scan reachable indices in layers. Each jump expands the current layer to the farthest endpoint any index in it can reach. O(n) time and O(1) space.
"""
class Solution:
    def jump(self, nums):
        jumps = end = farthest = 0
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == end:
                jumps += 1
                end = farthest
        return jumps
