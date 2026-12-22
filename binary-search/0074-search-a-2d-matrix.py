class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        l, r = 0, m * n - 1

        while l <= r:
            mid = (l + r) // 2
            i = mid // n
            j = mid % n

            mid_num = matrix[i][j]

            if mid_num == target:
                return True
            elif mid_num > target:
                r = mid - 1
            else:
                l = mid + 1

        return False