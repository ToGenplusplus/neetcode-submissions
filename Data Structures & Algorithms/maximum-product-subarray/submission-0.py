class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        """
            nums = [2,4,-3,5]
            [2],2
            [2,4], 8
            [2,4,-3]-24
            [2,4,-3,5], -120
            [4],4
            [4,-3],-12
            [4,-3,5], -60
            [-3], -3
            [-3,5], -15
            [5],5

            [2], mp[0] = 2
            [2,4], 
                4 is > mp[0]
                4 * mp[0] = 8 > 4
                mp[1] = 8
            [2,4,-3]
                -3 < mp[1]
                -3 * mp[1] = -24 < mp[1]
                mp[2] = mp[1] = 8
            [2,4,-3,5]
                5 < mp[2]
                5 * mp[2] = -60 < mp[2]
                mp[3] = mp[2] = 8


            [2,-2,-4,5]
            i , curr_min, curr_max, global_max
            0, 2,2,2
            1, 2,2,2
                prevmax = 2
                curr_max = max(-2, -2 * 2, -2 * 2) = -2
                curr_min = min(-2, -2 * 2, -2 * 2) = -4
            2.-4,-2,2
                prevmax = -2
                curr_max = max(-4, -2 * -4, -4 * -4) = 16
                curr_min = min(-4, -2 * -4, -4 * -4) = -4
            3,-4,16,16
                prevmax = 16
                curr_max = max(5, -4 * 5, 16 * 5) = 80
                curr_min = min(5, -4 * 5, 16 * 5) = -20
            4,-20,80,80 - return 80
        """
        if not nums:
            return 0

        res = 0
        curr_min = curr_max = res = nums[0]
        
        for i in range(1, len(nums)):
            prev_max = curr_max

            curr_max = max(nums[i], curr_min * nums[i], curr_max * nums[i])
            curr_min = min(nums[i], curr_min * nums[i], prev_max * nums[i])

            res = max(res, curr_max)

        return res

