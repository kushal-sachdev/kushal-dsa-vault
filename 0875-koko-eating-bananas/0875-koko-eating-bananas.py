class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        s = 1
        e = max(piles)
        while s <= e :
            time = 0 
            mid = (s+e) // 2 
            for banana in piles :
                if banana % mid == 0 :
                    time += banana // mid 
                else :
                    time += (banana // mid) + 1 
            if time <= h :
                ans = mid 
                e = mid - 1 
            else :
                s = mid + 1 

        return ans 


        