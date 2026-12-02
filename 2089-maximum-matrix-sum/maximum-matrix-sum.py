class Solution:
    def maxMatrixSum(self, matrix: list[list[int]]) -> int:
        total = 0
        negative_count = 0
        min_val = float('inf')

        for row in matrix:
            for num in row:
                total += abs(num)
                min_val = min(min_val, abs(num))

                if num < 0:
                    negative_count += 1

        if negative_count % 2 == 1:
            total -= 2 * min_val
        return total