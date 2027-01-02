class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        need = [0] * 26
        for char in s1:
            need[ord(char) - 97] += 1

        left = 0
        for right, char in enumerate(s2):
            c = ord(char) - 97
            need[c] -= 1
            while need[c] < 0:
                need[ord(s2[left]) - 97] += 1
                left += 1
            if right - left + 1 == len(s1):
                return True

        return False