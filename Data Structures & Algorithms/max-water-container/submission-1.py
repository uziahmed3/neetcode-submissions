class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        m = 0

        while l < r:
            b = min(heights[l], heights[r])
            w = (r - l) * b
            m = max(m,w)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return m
