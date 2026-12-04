class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)
        count = 1
        max_freq = 1
        ans = nums[0]
        
        for i in range(1, n):
            if nums[i] == nums[i-1]:
                count += 1
            else:
                count = 1
            
            if count > max_freq:
                max_freq = count
                ans = nums[i]
        
        return ans

            
        