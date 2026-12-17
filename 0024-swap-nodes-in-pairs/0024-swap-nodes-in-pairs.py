"""LeetCode #24: https://leetcode.com/problems/swap-nodes-in-pairs/

Rewire each pair after a dummy head, leaving a final unpaired node unchanged. O(n) time and O(1) extra space.
"""
class Solution:
    def swapPairs(self, head):
        dummy = prev = ListNode(0, head)
        while prev.next and prev.next.next:
            a, b = prev.next, prev.next.next
            a.next = b.next
            b.next = a
            prev.next = b
            prev = a
        return dummy.next
