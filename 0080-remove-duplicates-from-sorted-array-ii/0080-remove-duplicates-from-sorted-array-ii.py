class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        dic = {}
        for ele in nums :
            if ele in dic :
                dic[ele] += 1 
            else :
                dic[ele] = 1 

        for ele in dic :
            while dic[ele] > 2 :
                nums.remove(ele) 
                dic[ele] -= 1 

        return len(nums)
                    