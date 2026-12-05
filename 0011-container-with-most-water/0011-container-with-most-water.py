class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0 
        right = len(height) - 1 
        best = 0 
        while right > left :
            area = min(height[right],height[left]) * (right-left)
            best = max(best,area)
            if height[right] > height[left] :
                left += 1 
            else :
                right -= 1 
        return best 

