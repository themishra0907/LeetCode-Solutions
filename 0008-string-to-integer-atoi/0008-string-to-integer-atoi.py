"""LeetCode #8: https://leetcode.com/problems/string-to-integer-atoi/

Skip leading spaces, read a sign and digits, and clamp to signed 32-bit bounds. O(n) time and O(1) extra space.
"""
class Solution:
    def myAtoi(self, s: str) -> int:
        i, n = 0, len(s)
        while i < n and s[i] == ' ':
            i += 1
        sign = 1
        if i < n and s[i] in '+-':
            sign = -1 if s[i] == '-' else 1
            i += 1
        limit = 2**31 if sign < 0 else 2**31 - 1
        value = 0
        while i < n and '0' <= s[i] <= '9':
            value = value * 10 + ord(s[i]) - ord('0')
            if value > limit:
                return sign * limit
            i += 1
        return sign * value
