class Solution:
    def simplifyPath(self, path: str) -> str:
        """How this solution works.

        Keep a stack of the directories that are still in the path.
        Empty pieces and '.' leave it unchanged; '..' removes one
        directory unless the stack is already empty (the root).
        Everything else is a directory name, even '...'. For example,
        '/a//b/.././c/' becomes '/a/c'. Time and space: O(len(path)).
        """
        folders = []
        for part in path.split('/'):
            if not part or part == '.':
                continue
            if part == '..':
                if folders:
                    folders.pop()
            else:
                folders.append(part)
        return '/' + '/'.join(folders)
