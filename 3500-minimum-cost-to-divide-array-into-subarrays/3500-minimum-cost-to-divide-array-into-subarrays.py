from collections import deque
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        """Charge k times the remaining cost at each segment start.
        Then a cut contributes a line whose slope is minus the cost prefix.
        Slopes decrease and query points increase, so a deque gives O(n)
        time and O(n) space.
        """
        total = sum(cost)
        hull = deque([(0, k * total)])
        x = prefix = best = 0

        for value, weight in zip(nums, cost):
            x += value
            prefix += weight
            while len(hull) > 1 and (
                hull[0][0] * x + hull[0][1] >= hull[1][0] * x + hull[1][1]
            ):
                hull.popleft()
            m, b = hull[0]
            best = x * prefix + m * x + b
            m3, b3 = -prefix, best + k * (total - prefix)
            while len(hull) > 1:
                m1, b1 = hull[-2]
                m2, b2 = hull[-1]
                if (b2 - b1) * (m2 - m3) < (b3 - b2) * (m1 - m2):
                    break
                hull.pop()
            hull.append((m3, b3))

        return best
