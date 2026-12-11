class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        n = len(nums)
        lis = [1] * n
        res = 1

        for i in range(1,n):
            for j in range(i):
                if j > 0 and nums[j] == nums[j-1]:
                    continue
                if nums[i] > nums[j]:
                    lis[i] = max(lis[i], 1 + lis[j])
                    res = max(res, lis[i])

        return res
        """
            nums = [0,3,1,3,2,3] -> 4

            [0] -> 1
            [0,-3]
                i = 0, lis=1
                i=1, num[i] = -3, -3 < max_prev_seen = 0, -3 start of a new subsequence
                lis[1] = 1
            [0,-3,1]
                i= 2, num[i] = 1
                1 > max_prev_seen (0), which was at index 0,
                lis[0] = 1, so lis[2] = 1 + lis[0] =2
            [0,-3,-2]
                i= 2, num[i] = -2
                -2 < max_prec_seen(0), 
                -2 start of new subsequence - wrong outcome
                    -2 > -3, so -2 should continue the subsequence 
                    making lis = 2[-3,-2]
            [0,-3,-2,-1]
                i= 3, num[i] = -1
                -1 > nums[0] - false
                -1 > nums[1] - yes
                    lis[1] = 1, lis[3] = lis[1] + 1 = 2
                -1 > nums[2] - yes
                    lis[3] = max(list[3], 1 + lis[2]) = 3
            [0,-3,-2,-5]
                i= 3, num[i] = -5
                -5 > nums[0] - false
                -5 > nums[1] - false
                -5 > nums[2] - false - global lis = 2
                lis[3] remains the same which is 1

            nums = [9,1,4,2,3,3,7]
            i, nums[i], lis[i], res
            0,9,1,1
            1,1,1,1
                j,nums[j]
                0, 9 , 1 < 9, do nothing
            2,4,1,1
                j,nums[j]
                0,9,4 < 9 - do nothing
                1,1,4 > 1 - lis[2] = max(lis[2], 1 + lis[1]) = 2
            3,2,1,2
                j,nums[j]
                0,9,2 < 9 - do nothing
                1,1,2 > 1 - lis[3] = max(lis[3], 1 + lis[1]) = 2
                2,4,2 < 4, do nothing
            4,3,1,2
                j,nums[j]
                0,9,3 < 9 - do nothing
                1,1,3 > 1 - lis[4] = max(lis[4], 1 + lis[1]) = 2
                2,4,3 < 4, do nothing
                3,2, 3 > 2 - lis[4] = max(lis[4], 1 + lis[3]) = 3
            5,3,1,3
                j,nums[j]
                0,9,3 < 9 - do nothing
                1,1,3 > 1 - lis[5] = max(lis[5], 1 + lis[1]) = 2
                2,4,3 < 4, do nothing
                3,2, 3 > 2 - lis[5] = max(lis[5], 1 + lis[3]) = 3
                4,3,3 = 3 do nothing
            6,7,1,3
                j,nums[j]
                0,9,7 < 9 - do nothing
                1,1,7 > 1 - lis[6] = max(lis[6], 1 + lis[1]) = 2
                2,4,7 > 4, lis[6] = max(lis[6], 1 + lis[1]) = 2
                3,2, 7 > 2 - lis[6] = max(lis[6], 1 + lis[3]) = 3
                4,3,7 > 3 - lis[6] = max(lis[6], 1 + lis[4]) = 4
                5,3,
                    nums[j] == nums[j - 1], continue
            end of loop , return res
        """