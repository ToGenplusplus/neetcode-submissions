from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if k == len(nums):
            return [max(nums)]

        w_q = deque()
        res = []

        for i in range(len(nums)):
            
            if w_q and w_q[0] < i - k + 1:
                w_q.popleft()

            while w_q and nums[i] > nums[w_q[-1]]:
                w_q.pop()

            w_q.append(i)

            if i - k + 1 >= 0:
                res.append(nums[w_q[0]])

        return res

        """
            [1,2,1,0,4,2,6], k = 3

            i, res, w_q, nums[i]
            0,[],[0],1
            1,[],[0],2
                2 > n[w_q[-1]](1), pop 0 from w_q. = []
                add 1 to w_q
                i - k + 1 = 1 - 3 + 1 = -1
            2,[],[1],1
                1 = n[w_q[-1]](1), pop 0 from w_q. = []
                add 2 to w_q [1,2]
                i - k + 1 = 2 - 3 + 1 = 0 - first window
                append n[w_q[0]] to res = [2]
            3,[2],[1,2],0
                0 < n[w_q[-1]](1), add i to w_q = [1,2,3]
                i - k + 1 = 3 - 3 + 1 = 1 
                w_q[0] = 1 so w_q[0] is still the max in the current window
                append n[w_q[0]] to res = [2,2]
            4,[2,2],[1,2,3],4
                w_q[0] = 1 , i - k + 1 = 4 - 3 + 1 = 2 
                1 < 2, remove 1 from w_q = [2,3]
                4 > n[w_q[-1]] (0)
                    remove 3 from q = [2]
                4 > n[w_q[-1]] (1)
                    remove 1 from q = []
                append(4) to w_q = [4]
                window_start = index 2, max in [1,0,4] is 4
                append (4) to res[2,2,4]


        """

