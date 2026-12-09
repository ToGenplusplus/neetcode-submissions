class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        curr_sum = max_sum = nums[0]

        for i in range(1, len(nums)):
            curr_sum = max(curr_sum + nums[i], nums[i])

            max_sum = max(max_sum, curr_sum)

        return max_sum

        """
            [2,-3,4,-2,2,1,-1,4]
            2
            2,-3 = -1 < 2 - [2,-3]
            2,-3,4 = 3 > 2, 4 is > 3, = 4
            2,-3,4,-2

        """