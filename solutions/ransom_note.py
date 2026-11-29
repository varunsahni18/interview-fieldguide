from __future__ import annotations

class Solution:

    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        """Check consumable lowercase-letter inventory for a ransom note."""
        if len(ransomNote) > len(magazine):
            return False
        inventory = [0] * 26
        for character in magazine:
            inventory[ord(character) - ord('a')] += 1
        for character in ransomNote:
            index = ord(character) - ord('a')
            if inventory[index] == 0:
                return False
            inventory[index] -= 1
        return True
