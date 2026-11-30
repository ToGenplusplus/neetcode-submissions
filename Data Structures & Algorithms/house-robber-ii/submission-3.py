class Solution:
    def rob(self, nums: List[int]) -> int:
        
        if len(nums) < 2:
            return max(nums)

        def rob_houses(houses: list[int]) -> int:
            max_1 = 0
            max_2 = 0

            for house in houses:
                max_current = max(house + max_2, max_1)
                max_2, max_1 = max_1, max_current

            return max_1


        return max(rob_houses(nums[:-1]), rob_houses(nums[1:]))