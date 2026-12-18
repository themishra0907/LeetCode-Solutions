class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        """How this solution works

        Start in the top-left corner and walk right, down, left, and up.
        Turn clockwise whenever the next cell is outside the square or
        already filled. That follows the outside edge first and then the
        edge of each smaller square, without revisiting a cell.

        For n = 3, the walk fills the outer ring with 1 through 8,
        then places 9 in the center. For n = 1, it writes just 1.

        Time: O(n^2). Extra space: O(1), not counting the output matrix.
        """
        matrix = [[0] * n for _ in range(n)]
        row = col = 0
        dr, dc = 0, 1

        for value in range(1, n * n + 1):
            matrix[row][col] = value
            nr, nc = row + dr, col + dc
            if not (0 <= nr < n and 0 <= nc < n) or matrix[nr][nc]:
                dr, dc = dc, -dr
            row, col = row + dr, col + dc

        return matrix
