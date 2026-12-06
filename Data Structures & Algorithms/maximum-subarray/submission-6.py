class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        total = nums[0]
        for num in nums[1:]:
            if total + num < num:
                total = num
            else:
                total += num
            
            res = max(res, total)
        
        return res