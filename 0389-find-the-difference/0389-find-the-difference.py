class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        li = list(t) 
        for ele in s :
            li.remove(ele) 
        return li[0]