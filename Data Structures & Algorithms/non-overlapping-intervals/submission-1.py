class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        """
            approach 1
            key=lambda x: (x[0], x[1])
            intervals=[[1,4],[2,3],[2,4],[3,5]]




            i, hold = [], res, int[i]
            1, [[1,4], 0, [2,3]
                2 < 4 (overlap)
                    4 -1 = 3, 3-2 = 1, pop [1,4] from hold and add [2,3] to hold
                    res += 1
            2, [[2,3]], 1, [2,4]
                2 < 3 (overlap)
                    3 - 2 = 1,
                    4 - 2 = 1, int[i] has > overlap, discard
                    res += 1
            3, [[2,3]], 2, [3,5]
                3 = 3, do nothing
            end - return res = 2

            approach 2:

            intervals = [[1, 5], [4, 7], [5, 8]]

            i, prev_end, res, int[i]

            1, 5, 0, [4,7]
                4 < 5 (overlap)
                5 < 7, discard [4,7] keep [1,5] (less likely to overlap in the future)
                res += 1
            2, 5, 1, [5,8]
                5 = 5 no overlap
            end - return res = 1
        """

        intervals.sort(key=lambda x: x[0])

        prev_end = intervals[0][1]

        res = 0

        for start, end in intervals[1:]:
            
            if start < prev_end:
                prev_end = min(prev_end, end)
                res += 1
            else:
                prev_end = end

        return res

