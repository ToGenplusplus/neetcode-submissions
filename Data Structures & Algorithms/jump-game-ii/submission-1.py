class Solution:
    def jump(self, nums: List[int]) -> int:
    
        """
            nums = [2,4,1,1,1,1]

            l,r,nums[r],farthest_curr,next_far
            0,0,2,2,2
            0,1,4,2
                nxt_far = max(2,4 + 1) = 5
                1 < 2, within current range
                4, farthest_next_range = 1 +4 =5 
            2,2,1,2,5
                nxt_far = max(5, 3) = 5
                2 = end of current range,
                left = 2 + 1 = 3
                range += 1 = 1
            3,3,1,5,5
                nxt_far = max(5, 3 + 1) = 5
                3 < curr_range
            3,4,1,5,5
                nxt_far = max(5, 4 + 1) = 5
                4 < far_curr

            3,5,1,5,5
                nxt_far = max(5, 5 + 1) = 6
                right == far_curr
                    range += 1

                     


            [2,0,4,1]

            farthest_curr,next_far,res,r,nums[r],res
            0,0,0,0,2
                nxt = max(0, 0 + 2) = 2
                0 == far_curr
                    res += 1
            2,2,1,1,0
                nxt = max(2, 1 + 0) = 2
                1 < far_curr
            2,2,1,2,4
                nxt = max(2, 4 + 2) = 6
                2 = far_curr
                    res += 1
            6,6,2,3,1 - break loop , return res
            
        """

        farthest_curr = next_farthest = 0

        res = 0

        for right in range(len(nums) - 1):
            
            next_farthest = max(next_farthest, right + nums[right])
            if right == farthest_curr:
                farthest_curr = next_farthest
                res += 1
        
        return res
