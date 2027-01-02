class Solution:
    def findComplement(self, num: int) -> int:
        mask = 0 
        temp = num 
        while temp > 0 :
            mask = (mask*2) + 1 
            temp //= 2 
        return num ^ mask