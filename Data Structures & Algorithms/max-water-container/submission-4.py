class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ans = 0
        l, r = 0, len(heights) - 1
        while l < r:
            h = min(heights[l], heights[r])
            ans = max(ans, (r - l) * h)
            while l < r and heights[l] <= h:
                l += 1
            while l < r and heights[r] <= h:
                r -= 1

        return ans