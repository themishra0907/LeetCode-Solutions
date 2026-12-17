"""LeetCode #19: https://leetcode.com/problems/remove-nth-node-from-end-of-list/

Keep two pointers n nodes apart. Once the lead reaches the tail, bypass the next node after the trailing pointer. O(n) time and O(1) space.
"""
class Solution:
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0, head)
        slow = fast = dummy
        for _ in range(n):
            fast = fast.next
        while fast.next:
            fast = fast.next
            slow = slow.next
        slow.next = slow.next.next
        return dummy.next
