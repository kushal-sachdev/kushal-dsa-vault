class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        num = x ^ y 
        count = 0 
        while num > 0 :
            r = num % 2 
            if r == 1 :
                count += 1 
            num //= 2 
        return count