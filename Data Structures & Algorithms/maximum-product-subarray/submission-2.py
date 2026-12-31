class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        res = nums[0]

        curr_min, curr_max = 1, 1

        for num in nums:
            og_max = curr_max

            curr_max = max(num, num * curr_min, num * curr_max)
            curr_min = min(num, num * curr_min, num * og_max)

            res = max(res, curr_max)

        return res
        """
            nums = [2,-3,5,4]

            i, nums[i], minsf, maxsf, res
            0, 2, 1,1,0
                maxsf = 2
                minsf = 2
                res = max(0,2) = 2
            1, -3, 2,2,2
                maxsf = max(-3, -3 * 2, -3 * 2) = -3
                minsf = min(-3, -3 * 2, -3 * 2) = -6
                res = max(2, -3) = 2
            2,5,-6,-3
                maxsf = max(5, 5 * -3, 5 * -6) = 5
                minsf = min(5, 5 * -3, 5 * -6) = -30
                res = max(-3,5) = 5
        """