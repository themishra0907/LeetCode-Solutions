"""LeetCode #44: https://leetcode.com/problems/wildcard-matching/

Track matching prefixes. A star consumes either zero characters or one more character following an existing match. O(mn) time and O(n) extra space for a pattern of length n.
"""
class Solution:
    def isMatch(self, s, p):
        prev = [False] * (len(p) + 1)
        prev[0] = True
        for j, token in enumerate(p, 1):
            prev[j] = prev[j - 1] and token == '*'
        for ch in s:
            cur = [False] * len(prev)
            for j, token in enumerate(p, 1):
                if token == '*':
                    cur[j] = cur[j - 1] or prev[j]
                else:
                    cur[j] = prev[j - 1] and (token == '?' or token == ch)
            prev = cur
        return prev[-1]
