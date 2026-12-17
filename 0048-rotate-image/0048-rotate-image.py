"""LeetCode #48: https://leetcode.com/problems/rotate-image/

Transpose the matrix in place, then reverse each row. This maps (r,c) to (c,n−1−r). O(n²) time and O(1) extra space.
"""
class Solution:
    def rotate(self, matrix):
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()
