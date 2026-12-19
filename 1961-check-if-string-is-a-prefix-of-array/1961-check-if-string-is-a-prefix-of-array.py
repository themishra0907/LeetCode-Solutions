from typing import List


class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        """How this solution works

        Keep an index into s and match each whole word at that position.
        If a word does not match, adding more words cannot fix that mismatch.
        Return True only when the index reaches the end of s exactly after
        a word. For example, 'car' matches ['ca', 'r', 'pet'], but not
        ['carpet']: stopping partway through a word is not allowed.

        Time: O(len(s)) in the worst case. Extra space: O(1).
        """
        pos = 0
        for word in words:
            if not s.startswith(word, pos):
                return False
            pos += len(word)
            if pos == len(s):
                return True
        return False
