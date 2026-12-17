"""LeetCode #16: https://leetcode.com/problems/3sum-closest/

Sort, fix one value, and move the other two pointers toward the target. O(n²) time; Python sorting may use O(n) extra space.
"""
class Solution:
    def threeSumClosest(self, nums, target):
        nums.sort()
        best = sum(nums[:3])
        for i in range(len(nums) - 2):
            lo, hi = i + 1, len(nums) - 1
            while lo < hi:
                total = nums[i] + nums[lo] + nums[hi]
                if abs(total - target) < abs(best - target):
                    best = total
                if total == target:
                    return target
                if total < target:
                    lo += 1
                else:
                    hi -= 1
        return best
