class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = {}
        chars = {}

        for char in t:
            need[char] = need.get(char, 0) + 1

        have = 0              # how many letters have enough copies
        left = 0
        start = 0
        best = len(s) + 1     # bigger than any real window

        for right, char in enumerate(s):
            chars[char] = chars.get(char, 0) + 1
            if char in need and chars[char] == need[char]:
                have += 1

            while have == len(need):
                if right - left + 1 < best:
                    best = right - left + 1
                    start = left

                out = s[left]
                if out in need and chars[out] == need[out]:
                    have -= 1
                chars[out] -= 1
                left += 1

        if best > len(s):
            return ""
        return s[start:start + best]