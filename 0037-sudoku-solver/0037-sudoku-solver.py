"""LeetCode #37: https://leetcode.com/problems/sudoku-solver/

Track used digits as bit masks. Fill the blank with the fewest legal choices and backtrack on conflicts. For E blanks, O(E·9^E) worst-case time and O(E) search space.
"""
class Solution:
    def solveSudoku(self, board):
        rows, cols, boxes = [0]*9, [0]*9, [0]*9
        empty = []
        full = (1 << 9) - 1
        for r in range(9):
            for c in range(9):
                b = r//3*3 + c//3
                if board[r][c] == '.':
                    empty.append((r,c,b))
                else:
                    bit = 1 << (int(board[r][c]) - 1)
                    rows[r] |= bit
                    cols[c] |= bit
                    boxes[b] |= bit
        def search(i):
            if i == len(empty):
                return True
            best, choices, count = i, 0, 10
            for j in range(i,len(empty)):
                r,c,b = empty[j]
                mask = full & ~(rows[r] | cols[c] | boxes[b])
                n = mask.bit_count()
                if n < count:
                    best, choices, count = j, mask, n
                    if n == 0:
                        return False
            empty[i],empty[best] = empty[best],empty[i]
            r,c,b = empty[i]
            while choices:
                bit = choices & -choices
                choices ^= bit
                rows[r] |= bit
                cols[c] |= bit
                boxes[b] |= bit
                board[r][c] = str(bit.bit_length())
                if search(i+1):
                    return True
                rows[r] ^= bit
                cols[c] ^= bit
                boxes[b] ^= bit
            board[r][c] = '.'
            empty[i],empty[best] = empty[best],empty[i]
            return False
        search(0)
