"""LeetCode #22: https://leetcode.com/problems/generate-parentheses/

Backtrack through valid prefixes. Only close when an unmatched opening exists. O(n C_n) time and output space for Catalan number C_n; O(n) auxiliary space.
"""
class Solution:
    def generateParenthesis(self, n):
        result, path = [], []
        def visit(opened, closed):
            if closed == n:
                result.append(''.join(path))
                return
            if opened < n:
                path.append('(')
                visit(opened + 1, closed)
                path.pop()
            if closed < opened:
                path.append(')')
                visit(opened, closed + 1)
                path.pop()
        visit(0, 0)
        return result
