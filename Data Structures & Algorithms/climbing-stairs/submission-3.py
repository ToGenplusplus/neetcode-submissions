class Solution:
    def climbStairs(self, n: int) -> int:
        if n < 4:
            return n

        num_distinct = [0] * (n + 1)

        for i in range(4):
            num_distinct[i] = i
        for i in range(4, n + 1):
            num_distinct[i] = num_distinct[i - 1] + num_distinct[i - 2]

        return num_distinct[n]
        """
            n = 0 -> 1
            n = 1 -> 1
            n = 2
                either i came from step 1 or step 0 -> 2

            n = 3 -> 3
                1,1,1
                1,2
                2,1
            n = 4 -> 5 = cs(n-1) + cs(n-2) = cs(3) + cs(2)
                1,1,1,1
                1,1,2
                1,2,1
                2,1,1
                2,2
            n = 5
                1,1,1,1,1
                1,1,1,2
                1,1,2,1
                1,2,1,1
                1,2,2
                2,2,1
                2,1,2
                2,1,1,1
                - 8 -> cs(4) + cs(3)
        """