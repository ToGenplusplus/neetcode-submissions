class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        prev_max = prev_min = res = nums[0]

        for i in range(1, len(nums)):

            new_max = max(nums[i], nums[i] * prev_max, nums[i] * prev_min)
            new_min = min(nums[i], nums[i] * prev_max, nums[i] * prev_min)

            res = max(res, new_max)

            prev_max, prev_min = new_max, new_min

        return res
        """
            [-3,0,-2]
            i, nums[i], p_max, p_min,res
            1,0,-3,-3,-3
                new_max = max(0, 0 * -3, 0 * -3) = 0
                new_min = min(0, 0 * -3, 0 * -3) = 0
                res = -3 < new_max, res = 0
            2,-2,0,0,0
                new_max = max(-2, -2 * 0, -2 * 0) = 0
                new_min = min(-2,-2 * 0, -2 * 0 ) = -2


        """

        """
            nums = [2,4,-3,5] -> 8 (2,4)

            nums = [2,4,-2,-2] -> 32 entire array

            start, max, min = nums[0]
            i, nums[i], operation, result
            1,4
                4 x prev_max (2) = 8
                8 > 4, prev_max = 8
            2, -2
                -2 x 8 = -16 
                -16 < 8
            3,-2
                -2 x 8 = -16
                -16 < 8

            return prev_max = 8
                this is wrong should be 32
                our cumm product up until index 3 is -16 
                but we are only tracking the max which is 8
                since nums[3] < 0 
                 max * nums[3] < 0
                 -16 * nums[3] > 0
                 we donnt want to discard negative values, sine - * - can
                 lead to a larger possitive than max

            nums = [2,4,-2,-2]

            start, max, min = nums[0]
            i, nums[i], p_max, p_min
            1, 4,2,2
                4 * 2 = 8 - max
                        4 - min
            2,-2,8,4
                new_max = max(-2, -2 * 8, -2 * 4) = -2
                new_min = min(-2, -2 * 8, -2 * 4) = -16
            3,-2,-2,-16
                new_max = max(-2, -2 * -2, -2 * -16) = 32
                new_min = min(-2, -2 * -2, -2 * -16) = -2

            nums = [2,4,-2,2]
            start, max, min = nums[0]
            i, nums[i], p_max, p_min,glob_max
            1,4,2,2,2
                new_max = max(4, 4 * 2, 4 * 2) = 8
                new_min = min(4, 4 * 2, 4 * 2) = 4
            2,-2,8,4,8
                new_max = max(-2, -2 * 8, -2 * 4) = -2
                new_min = min(-2, -2 * 8, -2 * 4) = -16
            3,2,-2-16,8
                new_max = max(2, 2 * -2, 2 * -16) = 2
                new_min = min(2, 2 * -2, 2 * -16) = -32

            return glob max
        """