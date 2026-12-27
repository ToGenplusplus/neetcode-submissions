class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        """
            candidates = [9,2,2,4,6,1,5], target = 8

            candidates.sort()
            [1,2,2,4,5,6,9]
            [],0,0
                0 < 8
                [0 .. 7]
                [1],1,1 
                    1 < 8
                    [1..8]
                    [1,2],3,2
                        3 < 8
                        [2...]
                        [1,2,2],5,3   
                        [1,2,4],7,4   
                        [1,2,5],8,5
                            8 = 8 - add [1,2,5] to res, return   
                    [1,2],3,3
                        3 < 8
                        [2...]
                        [1,2,4],7,4   
                        [1,2,5],8,5

                    [1,4],5,4
                    [1,5],6,5
                    ...
                [2],2,2
                [2],2,3
                ...
                [1],1
                    [1,2],3,2
                        3 < 8
                        add nums[i] where i [2,7]

                        [1,2,2],5,3
                            5 < 8
                            i [3,7]
                            [1,2,2,4],9 > 8 - return
                        [1,2,4],7,4
                        [1,2,5],8,5
                            8 = target - return
                        [1,2,6],9,6
                [2],2
                    [2,2],4
                    [2,4],6
                    [2,5],7
                    [2,6],8 = target - return
                    dont need to check
                    [2,9] guaranteed to be > than target 
        """
        candidates.sort()
        res = []

        def dfs(path, curr_sum, index):
            if curr_sum == target:
                res.append(list(path))
                return

            for i in range(index, len(candidates)):
                if i > index and candidates[i] == candidates[i - 1]:
                    continue
                if curr_sum + candidates[i] <= target:
                    path.append(candidates[i])
                    dfs(path, curr_sum + candidates[i], i + 1)
                    path.pop()

        dfs([],0,0)
        return res
