"""LeetCode #40: https://leetcode.com/problems/combination-sum-ii/

Advance past each chosen position and skip equal values at the same recursion depth. This uses each position once and avoids duplicate paths. O(n·2^n) worst-case time and O(n) extra space excluding output.
"""
class Solution:
    def combinationSum2(self, candidates, target):
        values = sorted(candidates)
        out, path = [], []
        def search(start,left):
            if left == 0:
                out.append(path[:])
                return
            for j in range(start,len(values)):
                v = values[j]
                if v > left:
                    break
                if j > start and v == values[j-1]:
                    continue
                path.append(v)
                search(j+1,left-v)
                path.pop()
        search(0,target)
        return out
