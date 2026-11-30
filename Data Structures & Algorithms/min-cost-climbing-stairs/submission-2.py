class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        min_2 = 0
        min_1 = 0

        for i in range(2, len(cost) + 1):
            current = min(cost[i - 1] + min_1, cost[i - 2] + min_2)

            min_2 = min_1
            min_1 = current

        return min_1
        """     
            cost = [1,2,1,2]
            i| cost[i - 1] | min_1 | cost[i-2] | min_2
            2 | 2 | 0 | 1 | 0
                current = min(2 + 0, 1 + 0) = 1
                min_2 = 0
                min_1 = 1 
            3,1,1,2,0
                current = min(1 + 1, 2 + 0) = 2
                min_2 = 1
                min_1 = 2
            4,2,2,1,1
                current = min(2 + 2,  1+ 1) = 2
                min_2 = 2
                min_1 = 2


            [1,2]
            top = 2
                either i came from step
                    2 - 1 = 1 = c[1] = 2
                    2 - 2 = 0 = c[0] = 1
                    min(c[1], c[0]) = 1 -> result
            
            [1,2,3]
                top = 3
                    to reach 2, min cost = 1


            cost = [1,2,1,2]

                
                dp[2] = min(1 + 0, 2 + 0) = 1
                dp[3] = min(2 + 0, 1 + 1) = 2
                dp[4] = min(1 + 1, 2 + 2) = 2

        """