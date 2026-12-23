class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        start = 0 
        end = m*n - 1 

        while start <= end :

            mid = (start + end) // 2 
            row = mid // n 
            colum = mid % n 

            if matrix[row][colum] == target :
                return True 
            elif matrix[row][colum] > target :
                end = mid - 1 
            else :
                start = mid + 1 
        return False 