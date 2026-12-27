class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        blah = set()
        for ele in nums :
            if ele in blah :
                return ele 
            else :
                blah.add(ele)