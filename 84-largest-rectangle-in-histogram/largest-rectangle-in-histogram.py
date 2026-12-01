class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        n = len(heights)
        maxarea = 0

        # for i in range(n):
        #     height = heights[i]

        #     right = i + 1
        #     while right < n and heights[right] >= height:
        #         right += 1
        #     left = i
        #     while left >= 0 and heights[left] >= height:
        #         left -= 1

        #     right -= 1
        #     left += 1
        #     maxarea = max(maxarea, height * (right - left + 1))
        # return maxarea

        stack = []
        for i in range(n + 1):
            while stack and (i == n or heights[stack[-1]] >= heights[i]):
                height = heights[stack.pop()]
                width = i if not stack else i - stack[-1] -1
                maxarea = max(maxarea, height * width)
            stack.append(i)
        return maxarea
