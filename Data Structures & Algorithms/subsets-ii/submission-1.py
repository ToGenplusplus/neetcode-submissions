class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        """
            Input: nums = [1,2,1]
            nums.sort()
            [1,1,2]
            []
                [1]
                    [1,1]
                        [1,1,2]
                    [1,2]
                [1] - skip, duplicate 1
                [2]
                    [2,1]
                    [2,1]
        """

        res = []
        nums.sort()
        
        def get_subset(i, subset):
            res.append(list(subset))

            for j in range(i, len(nums)):
                if j > i and nums[j] == nums[j - 1]:
                    continue
                subset.append(nums[j])
                get_subset(j + 1, subset)
                subset.pop()

        get_subset(0, [])
        return res
        """
        0,[]
            [1],1
                [1,1],2
                [1,2],3
            [2],3


        """

        