class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        res = []

        for i in range(len(intervals)):
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:]

            elif newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
            else:
                newInterval = [min(intervals[i][0], newInterval[0]), max(intervals[i][1], newInterval[1])]
        
        res.append(newInterval)
        return res
            
        """
            intervals = [[1,3],[4,6], 8,10], newInterval = [2,5]

            [1,3], 2 is <= 3, newInterval = [1,5]

            [4,6], 4 <= 5, new interval = [1,6]
            [8,10]

            [[2,4],[5,8]], [0,1]
            1 is < 2 - insert [0,1] in beginning
            [[2,4],[5,8]], [9,10]

            9 > 4
            9 > 8
            insert [9,10] into end , return
            [[2,4],[5,8]], [6,7]

            6 > 4
            6 <= 8, 
                min(5,6) is start of new interval
                7 <= 8, max(7,8) is end of interval

            [[2,4],[5,8],[10,12]], [6,7]
            [2,4]
                6 > 4, res = [2,4]
            [5,8]
                6 < 
        """
        

            
