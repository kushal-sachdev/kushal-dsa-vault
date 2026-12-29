class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        result = []
        top = 0 
        bottom = len(matrix) - 1 
        left = 0 
        right = len(matrix[0]) - 1 

        while bottom >= top and right >= left :

            for i in range(left,right+1) :
                result.append(matrix[top][i]) 
            top += 1 

            for j in range(top,bottom+1):
                result.append(matrix[j][right]) 
            right -= 1 

            if bottom >= top :
                for k in range(right,left - 1, -1):
                    result.append(matrix[bottom][k])
                bottom -= 1 

            if right >= left :
                for l in range(bottom,top - 1, -1) :
                    result.append(matrix[l][left])
                left += 1 

        return result


