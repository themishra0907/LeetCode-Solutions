"""LeetCode #17: https://leetcode.com/problems/letter-combinations-of-a-phone-number/

Build every choice of one letter per digit with a Cartesian product. O(dP) time and output space for d digits and P combinations.
"""
from itertools import product

class Solution:
    def letterCombinations(self, digits):
        if not digits:
            return []
        letters = ('abc', 'def', 'ghi', 'jkl', 'mno', 'pqrs', 'tuv', 'wxyz')
        return [''.join(chars) for chars in product(*(letters[int(d) - 2] for d in digits))]
