class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        """
            Input: nums = [1,2,3]

            [],0
                [1],1
                    [1,2],2
                        [1,2,3],3
                    [1,3],3
                [2]2
                        [2,3],3
                [3],3

        """
        res = []
        def get_subset(path, index):
            res.append(list(path))
            if index >= len(nums):
                return 

            for i in range(index, len(nums)):
                path.append(nums[i])
                get_subset(path, i + 1)
                path.pop()


        get_subset([], 0)
        return res