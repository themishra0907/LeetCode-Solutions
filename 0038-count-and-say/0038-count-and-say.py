"""LeetCode #38: https://leetcode.com/problems/count-and-say/

Encode each consecutive run as its length followed by its digit. Time is proportional to the total lengths scanned; space is proportional to the largest term.
"""
from itertools import groupby

class Solution:
    def countAndSay(self, n):
        term = '1'
        for _ in range(n-1):
            term = ''.join(str(sum(1 for _ in run)) + digit
                           for digit, run in groupby(term))
        return term
