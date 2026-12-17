"""LeetCode #49: https://leetcode.com/problems/group-anagrams/

Use each word's lowercase letter-count tuple as its group key. For n words of total length L, O(L+26n) time; group keys use O(26g) space for g groups, plus output references.
"""
class Solution:
    def groupAnagrams(self, strs):
        groups = {}
        for word in strs:
            count = [0] * 26
            for ch in word:
                count[ord(ch) - ord('a')] += 1
            groups.setdefault(tuple(count), []).append(word)
        return list(groups.values())
