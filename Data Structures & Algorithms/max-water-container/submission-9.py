class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        largestArea = 0

        while l < r:
            curArea = (r - l) * min(heights[l], heights[r])
            largestArea = max(largestArea, curArea)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return largestArea