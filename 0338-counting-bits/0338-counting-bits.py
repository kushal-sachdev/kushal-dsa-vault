class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = []
        for i in range(n+1):
            no1 = 0 
            while i > 0 :
                if (i&1) == 1 :
                    no1 += 1 
                i >>= 1 
            ans.append(no1)
        return ans 