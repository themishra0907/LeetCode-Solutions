"""LeetCode #42: https://leetcode.com/problems/trapping-rain-water/

Process the side with the lower known boundary. The higher boundary already limits the water calculation on that side. O(n) time and O(1) extra space.
"""
class Solution:
    def trap(self, height):
        l, r = 0, len(height)-1
        left_max = right_max = total = 0
        while l <= r:
            if left_max <= right_max:
                left_max = max(left_max,height[l])
                total += left_max-height[l]
                l += 1
            else:
                right_max = max(right_max,height[r])
                total += right_max-height[r]
                r -= 1
        return total
