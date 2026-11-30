class Solution:
    def rob(self, nums: List[int]) -> int:
       
        if len(nums) < 3:
            return max(nums)

        max_2 = nums[0]
        max_1 = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            max_current = max(nums[i] + max_2, max_1)

            max_2, max_1 = max_1, max_current

        return max_1

        """
            nums = [1,1,3,3]

        i | max_1, max_2, max_current
        2, 1, 1, max(3 + 1, 1) = 4
        3, 4, 1, max(3 + 1, 4) = 4

        [2,9,8,3,6]
        i | max_1, max_2, max_current
        2 , 9, 2, max(8 + 2, 9) = 10
        3, 10, 9, max(3 + 9, 10) = 12
        4, 12, 10, max(6 + 10, 12) = 16
        5, 16, 12 

        nums=[2,1,1,2]
        i | max_1, max_2, max_current
        2, 1, 2, max(1 + 2, 1) = 3
        3, 3, 1, max(2 + 1, 3) = 3
        4, 3, 3


        """
        