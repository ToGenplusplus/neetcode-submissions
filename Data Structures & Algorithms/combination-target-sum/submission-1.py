class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        """
            nums = [2,5,6,9]
            target = 9
            []
                [2],2,0
                    2 < 9
                    decisions: add 2 or 5 or 6 or 9 to sum
                    [2,2],4,0
                        4 < 9
                        decisions: add 2 or 5 or 6 or 9 to sum
                        [2,2,2],6,0
                        [2,2,5],9,1
                            sum = target, add path to res, return
                        [2,2,6],10,2
                            sum > target, retrun
                    [2,5],7,1
                        7 < target, decisions add 5, 6 or 9
                        [2,5,5],12,1
                            sum > target, return
                [5],5,1
                [6],6,2
                    sum < target, decisions: add 6 or 9
                    [6,6],12,2
                        sum > target, return
                [9],9,3
                    sum = target, add path to res, return
        """

        res = []
        def check_combination(path, curr_sum, index):
            if curr_sum == target:
                res.append(list(path))
                return

            for i in range(index, len(nums)):
                if curr_sum + nums[i] <= target:
                    path.append(nums[i])
                    check_combination(path, curr_sum + nums[i], i)
                    path.pop()

        check_combination([],0,0)
        return res