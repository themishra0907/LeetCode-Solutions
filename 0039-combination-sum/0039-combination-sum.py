"""LeetCode #39: https://leetcode.com/problems/combination-sum/

Build nondecreasing candidate paths. Recurse at the same index to allow reuse, and stop a branch once a sorted value exceeds the remainder. Search is exponential in maximum combination length, with O(depth) stack plus the sorted copy and output.
"""
class Solution:
    def combinationSum(self, candidates, target):
        values = sorted(candidates)
        out, path = [], []
        def search(start, left):
            if left == 0:
                out.append(path[:])
                return
            for j in range(start, len(values)):
                v = values[j]
                if v > left:
                    break
                path.append(v)
                search(j, left-v)
                path.pop()
        search(0,target)
        return out
