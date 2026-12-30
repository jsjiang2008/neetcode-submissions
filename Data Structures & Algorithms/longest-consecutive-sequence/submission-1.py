class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        sort = sorted(nums)
        ans = 1
        curr = 1
        for i in range (1, len(sort)):
            if sort[i] == sort[i - 1] + 1:
                curr += 1
                ans = max(curr, ans)
            elif sort[i] == sort[i - 1]:
                continue
            else:
                curr = 1
            
        return ans