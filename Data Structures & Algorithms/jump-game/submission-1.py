class Solution:
    def canJump(self, nums: List[int]) -> bool:
        """
            nums = [1,2,0,1,0]
            n = len(nums) = 5
            
            i, goal, reachable from i
            3,4, yes, nums[i] = 1, 3+ 1 = 4 = goal, 3 is new goal
            2,3,no, nums[i] = 0
            1,3, yes, nums[i] 2, 1 +2 <= 3 = goal, new goal is 1
            0,1,yes, nums[i] = 1, 0 + 1 = 1 = goal
            -> True
        """

        goal = len(nums) - 1
        for i in range(len(nums) - 2, -1, -1):
            if i + nums[i] >= goal:
                goal = i

        return goal == 0