class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        u, d = 0, len(matrix) - 1
        row = -1
        while u <= d:
            m = (u + d) // 2
            if matrix[m][0] <= target:
                row = m
                u = m + 1
            else:
                d = m - 1
        if row == -1:
            return False
        l, r = 0, len(matrix[0]) - 1
        while l <= r:
            m = (l + r) // 2
            if matrix[row][m] > target:
                r = m - 1
            elif matrix[row][m] < target:
                l = m + 1
            else:
                return True
        return False
