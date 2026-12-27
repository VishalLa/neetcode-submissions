class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for col in range(len(matrix)):
            if target in matrix[col]:
                return True
        return False
        