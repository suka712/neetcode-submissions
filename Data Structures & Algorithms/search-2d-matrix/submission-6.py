class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        minrow = 0
        maxrow = len(matrix) - 1

        while minrow <= maxrow:
            midrow = (minrow + maxrow) // 2
            if target >= matrix[midrow][0] and target <= matrix[midrow][-1]:
                # binary search
                left = 0
                right = len(matrix[midrow]) - 1
                while left <= right:
                    mid = (left + right) // 2
                    if matrix[midrow][mid] == target:
                        return True
                    elif target > matrix[midrow][mid]:
                        left = mid + 1
                    elif target < matrix[midrow][mid]:
                        right = mid - 1
                return False
            elif target < matrix[midrow][0]:
                maxrow = midrow - 1
            elif target > matrix[midrow][0]:
                minrow = midrow + 1
        return False
        