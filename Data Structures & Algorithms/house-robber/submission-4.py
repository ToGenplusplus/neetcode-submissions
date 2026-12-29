class Solution:
    def rob(self, nums: List[int]) -> int:
        """
            nums = [2,9,8,3,6]
            i, nums[i], sum_rob, sum_skip, max_sum
            0, 2, 2, 0, 2
            1,9,9,2, 9
            2,8,10,9,10
            3,2,12,10,12
            4,6,16,12,16
        """
        if not nums:
            return 0

        prev_2 = 0
        prev_1 = nums[0]

        for i in range(1,len(nums)):
            max_amount = max(prev_1, nums[i] + prev_2)
            prev_2 = prev_1
            prev_1 = max_amount

        return prev_1