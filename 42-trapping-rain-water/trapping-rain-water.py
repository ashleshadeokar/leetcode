class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        # res = 0
        # if n == 0:
        #     return 0

        # for i in range(n):
        #     left = right = height[i]

        #     for j in range(i):
        #         left = max(left, height[j])
            
        #     for j in range(i + 1, n):
        #         right = max(right, height[j])

        #     res += min(left, right) - height[i]
        # return res

        left, right = [0] * n, [0] * n
        left[0] = height[0]
        for i in range(1, n):
            left[i] = max(left[i - 1], height[i])
        right[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            right[i] = max(right[i + 1], height[i])
        res = 0
        for i in range(n):
            res += min(left[i], right[i]) - height[i]
        return res