"""LeetCode #50: https://leetcode.com/problems/powx-n/

Use binary exponentiation and invert the base for a negative exponent. Higher-precision Decimal arithmetic avoids accumulated rounding near |x|=1 with large exponents. O(log(|n|+1)) multiplications and O(1) registers at fixed precision.
"""
from decimal import Decimal, localcontext

class Solution:
    def myPow(self, x, n):
        with localcontext() as ctx:
            ctx.prec = 50
            base = Decimal.from_float(x)
            if n < 0:
                base = Decimal(1) / base
                n = -n
            result = Decimal(1)
            while n:
                if n & 1:
                    result *= base
                n >>= 1
                if n:
                    base *= base
            return float(result)
