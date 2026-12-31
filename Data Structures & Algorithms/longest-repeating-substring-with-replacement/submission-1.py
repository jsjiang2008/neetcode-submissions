class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ans = 0
        freq = [0] * 26
        left = 0
        
        for right, char in enumerate(s):
            freq[ord(char) - ord('A')] += 1
            while right - left + 1 - max(freq) > k:
                freq[ord(s[left]) - ord('A')] -= 1
                left += 1
            ans = max(ans, right - left + 1)

        return ans
        

            