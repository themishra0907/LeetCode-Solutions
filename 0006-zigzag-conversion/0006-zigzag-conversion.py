"""LeetCode #6: Zigzag Conversion.

Move the active row down and up, reversing direction at the two ends.
Append each character to its row, then concatenate rows top to bottom.
Time: O(n). Extra space: O(n).
"""
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s
        rows = [[] for _ in range(numRows)]
        row, step = 0, 1
        for ch in s:
            rows[row].append(ch)
            if row == 0:
                step = 1
            elif row == numRows - 1:
                step = -1
            row += step
        return ''.join(''.join(row) for row in rows)
