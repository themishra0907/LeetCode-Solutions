"""LeetCode #23: https://leetcode.com/problems/merge-k-sorted-lists/

Keep one head per list in a min-heap keyed by value and list index. O(k + N log(k+1)) time and O(k) auxiliary space.
"""
from heapq import heapify, heappop, heappush

class Solution:
    def mergeKLists(self, lists):
        heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
        heapify(heap)
        dummy = tail = ListNode(0)
        while heap:
            _, i, node = heappop(heap)
            following = node.next
            tail.next = node
            tail = node
            if following:
                heappush(heap, (following.val, i, following))
        tail.next = None
        return dummy.next
