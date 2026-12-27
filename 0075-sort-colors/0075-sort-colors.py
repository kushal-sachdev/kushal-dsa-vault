class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zeroes = 0 
        ones = 0 
        twos = 0 

        for x in nums :
            if x == 0 :
                zeroes += 1 
            elif x == 1 :
                ones += 1 
            else :
                twos += 1 

        i = 0 
        for _ in range(zeroes):
            nums[i] = 0 
            i += 1 
        for _ in range(ones):
            nums[i] = 1 
            i+= 1 
        for _ in range(twos):
            nums[i] = 2 
            i += 1 
            