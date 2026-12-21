class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        """
            gas = [1,2,3,4], cost = [2,2,4,1]

            if sum(gas) < sum(cost) - its impossible to complete circuit - -1

            if sum(gas) >= sum(cost) - there exists a start such that circuit can
            be completed (total tank at end of circuit will be >= 0)

            diff[i] = gas[i] - cost[i]
            diff = [-1, 0, -1, 3], total = 1 so we know a solution exists

            i, start, curr_sum, diff[i]
            0, 0,0, -1, 
                0 + -1 = -1 < 0 - index 1 cannot be reached from index 0, this cannot be our start
                cs = 0
                s = s + 1 = 1
            1, 1, 0, 0
                0 >= curr_sum, valid start
            2, 1,0,-1
                0 + -1 = -1 < 0 - index 3 cannot be reached if starting from index 1, cannot be our start
            3,3,0,3
                0 + 3 > 0, valid start
            return start = 3
        """
        if sum(gas) < sum(cost):
            return -1

        curr_sum = 0
        start = 0

        for i in range(len(gas)):
            curr_sum += gas[i] - cost[i]
        
            if curr_sum < 0:
                curr_sum = 0
                start = i + 1

        return start
