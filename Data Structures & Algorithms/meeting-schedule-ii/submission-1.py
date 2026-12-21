"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        starts = sorted(i.start for i in intervals)
        ends  = sorted(i.end for i in intervals)

        rooms = 0
        e = 0

        for start in starts:

            if start < ends[e]:
                rooms += 1
            else:
                e += 1

        return rooms
        """
            intervals=[(1,5),(2,6),(3,7),(4,8),(5,9)]

            starts = (1,2,3,4,5)
            ends = (5,6,7,8,9)

            e, ends[e], rooms, start
            0,5,0,1
        """