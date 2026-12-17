"""LeetCode #32: https://leetcode.com/problems/longest-valid-parentheses/

Store unmatched opening indices above a boundary sentinel; each matched close measures the valid suffix, and an unmatched close starts a new boundary. O(n) time and O(n) space.
"""
class Solution:
    def longestValidParentheses(self, s):
        stack = [-1]
        best = 0
        for i, ch in enumerate(s):
            if ch == '(':
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    best = max(best, i - stack[-1])
        return best
