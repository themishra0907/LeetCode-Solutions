class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        """How this solution works.

        The cheapest way to reach a cell comes from the cheaper of
        its top and left neighbors. Keep one row of totals: dp[col]
        is the total from above before updating it, and dp[col - 1]
        is the new total on the left. For [[1, 3], [2, 1]], going
        down then right costs 1 + 2 + 1 = 4.
        Time: O(rows * cols). Extra space: O(cols).
        """
        cols = len(grid[0])
        dp = [0] * cols
        dp[0] = grid[0][0]
        for col in range(1, cols):
            dp[col] = dp[col - 1] + grid[0][col]

        for index in range(1, len(grid)):
            row = grid[index]
            dp[0] += row[0]
            for col in range(1, cols):
                dp[col] = row[col] + min(dp[col], dp[col - 1])
        return dp[-1]
