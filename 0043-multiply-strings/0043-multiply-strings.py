"""LeetCode #43: https://leetcode.com/problems/multiply-strings/

Multiply digit pairs into an array and carry left, without parsing either operand as a whole integer. O(mn) time and O(m+n) space.
"""
class Solution:
    def multiply(self, num1, num2):
        if num1 == '0' or num2 == '0':
            return '0'
        a,b = len(num1),len(num2)
        digits = [0]*(a+b)
        for i in range(a-1,-1,-1):
            x = ord(num1[i])-48
            for j in range(b-1,-1,-1):
                pos = i+j+1
                val = x*(ord(num2[j])-48) + digits[pos]
                digits[pos] = val%10
                digits[pos-1] += val//10
        start = int(digits[0] == 0)
        return ''.join(map(str,digits[start:]))
