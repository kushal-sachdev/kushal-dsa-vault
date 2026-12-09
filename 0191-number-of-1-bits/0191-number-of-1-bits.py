class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0 
        var = 1 
        for i in range(32):
            if (n & var) > 0 :
                count += 1 
            var <<= 1 
        return count