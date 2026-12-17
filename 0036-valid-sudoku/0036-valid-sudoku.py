"""LeetCode #36: https://leetcode.com/problems/valid-sudoku/

Use separate sets for each row, column and 3×3 box. Reject any repeated digit. A 9×9 board takes a single pass and constant space.
"""
class Solution:
    def isValidSudoku(self, board):
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        for r in range(9):
            for c in range(9):
                value = board[r][c]
                if value == '.':
                    continue
                box = (r // 3) * 3 + c // 3
                if value in rows[r] or value in cols[c] or value in boxes[box]:
                    return False
                rows[r].add(value)
                cols[c].add(value)
                boxes[box].add(value)
        return True
