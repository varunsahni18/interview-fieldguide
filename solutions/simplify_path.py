from __future__ import annotations

class Solution:
    def simplifyPath(self, path: str) -> str:
        """Lexically normalize an absolute Unix path without filesystem access."""
        directories: list[str] = []
        for component in path.split('/'):
            if component in ('', '.'):
                continue
            if component == '..':
                if directories:
                    directories.pop()
            else:
                directories.append(component)
        return '/' + '/'.join(directories)
