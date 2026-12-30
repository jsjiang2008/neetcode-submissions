class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ans = 0
        l, r = 0, len(heights) - 1
        while l < r:
            left, right = heights[l], heights[r]
            if left <= right:
                area = (r - l) * left
                l += 1
            else:
                area = (r - l) * right
                r -= 1
            if area > ans:
                ans = area

        return ans