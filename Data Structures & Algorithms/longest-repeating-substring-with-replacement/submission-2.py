class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ans = 0
        freq = {}
        left = 0
        max_freq = 0
        
        for right, char in enumerate(s):
            count = freq.get(char, 0) + 1
            freq[char] = count
            if count > max_freq:
                max_freq = count
            if right - left + 1 - max_freq > k:
                freq[s[left]] -= 1
                left += 1
                

        return len(s) - left
        

            