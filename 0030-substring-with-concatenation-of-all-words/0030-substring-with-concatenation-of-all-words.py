"""LeetCode #30: https://leetcode.com/problems/substring-with-concatenation-of-all-words/

Use a word-aligned sliding frequency window at each offset. Reset on unknown tokens and trim overrepresented words. Time O((|s|+k)w), including word slicing and hashing, and O(k) dictionary entries.
"""
from collections import Counter

class Solution:
    def findSubstring(self, s, words):
        width, count = len(words[0]), len(words)
        need = Counter(words)
        ans = []
        for offset in range(width):
            left, used = offset, 0
            have = Counter()
            for r in range(offset, len(s) - width + 1, width):
                word = s[r:r + width]
                if word not in need:
                    have.clear()
                    left, used = r + width, 0
                    continue
                have[word] += 1
                used += 1
                while have[word] > need[word]:
                    have[s[left:left + width]] -= 1
                    left += width
                    used -= 1
                if used == count:
                    ans.append(left)
        return ans
