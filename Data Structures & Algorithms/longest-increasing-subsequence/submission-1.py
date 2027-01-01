class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        lis = [1] * len(nums)
        res = 1

        for i in range(1, len(nums)):
            for j in range(i):
                if nums[i] > nums[j]:
                    lis[i] = max(lis[i], 1 + lis[j])
                    res = max(res, lis[i])

        return res
        """
            [9,1,4,2,3,3,7]

            lis = [1,1,1,1,1,1,1]
            i, nums[0:i], lis
            0, 9, 1
            1, [9,1], lis = [1,1,1,1,1,1,1]
                lis[0] = 1 and 1 is < than nums[0] so can't be an increasing subsequnce
            2, [9,1,4], lis = [1,1,2,1,1,1,1]
                lis[1] = 1
                4 is > than nums[1], increasing subsequnce, 
                lis[2] += 1 = 2
            3, [9,1,4,2], lis = [1,1,2,2,1,1,1]
                lis[2] = 2, 2 < nums[2], not increasing
                lis[1] = 1, 2 > 1, increasing, so lis[3] += 1 = 2
            4, [9,1,4,2,3], lis = [1,1,2,2,1,1,1]
                3 > 2(nums[3]), list[4] = max(list[4], 1 + lis[3]) = 3
                3 < 4(nums[2])
                3 > 1(nums[1]), list[4] = max(lis[4], 1 + lis[1]) = max(3,1) = 3
                3 < 9(nums[0])
            5, [9,1,4,2,3,3], lis = [1,1,2,2,3,1,1]
                3 = 3(nums[4]), 
                3 > 2(nums[3]), lis[5] = max(lis[5], 1 + lis[3]) = 3
                3 < 4(nums[2])
                3 > 1(nums[1]), lis[5] = max(lis[5], 1 + lis[1]) = max(3,1) = 3
                3 < 9(nums[0])
        """