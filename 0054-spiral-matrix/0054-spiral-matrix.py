class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        """How this solution works.

        Read the remaining rectangle one edge at a time, clockwise.
        Shrink each boundary as soon as its edge is read. Check again
        before the bottom and left edges so a final single row or
        column is not repeated. For [[1, 2], [3, 4]], the result is
        [1, 2, 4, 3]. Time: O(m*n); extra space: O(1) beyond the answer.
        """
        result = []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:
            for col in range(left, right + 1):
                result.append(matrix[top][col])
            top += 1
            for row in range(top, bottom + 1):
                result.append(matrix[row][right])
            right -= 1
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    result.append(matrix[bottom][col])
                bottom -= 1
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    result.append(matrix[row][left])
                left += 1
        return result
