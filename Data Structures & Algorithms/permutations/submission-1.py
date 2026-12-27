class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        visited = [False] * len(nums)
        res = []

        def get_permutation(path):
            print(f"input: {path}")
            if len(path) == len(nums):
                res.append(list(path))
                return

            for i in range(len(nums)):
                if not visited[i]:
                    visited[i] = True
                    path.append(nums[i]) 
                    get_permutation(path)
                    path.pop()
                    visited[i] = False

        get_permutation([])
        return res

        """
            Input: nums = [1,2,3]
            []
                [1] 
                    [1,2]
                        [1,2,3]
                [2]
                    [2,1]
                        [2,1,3]
                    [2,3]
                        [2,3,1]
                [3]
                    [3,1]
                    [3,2]
        """