from heapq import heapify, heappush, heappushpop
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        """
        [[1,2],[2,0],[4,2][2,2]], k = 2

        distances = [5, 4, 20, 8]

        using a min heap
        [1,2], 5, 5
        [2,0], 4, [4,5]
        [4,2], 20 len(heap) = k, 20 > 4 do nothing
        [2,2], 8, len(heap) = k, 8 > 4, do nothing

        using a max heap
        [1,2], 5, -5
        [2,0], 4, [-5, -4]
        [4,2], 20 len(heap) = k, -20 < -5 do nothing
        [2,2], 8, len(heap) = k, -8 < -5, do nothing
        """
        max_heap = []
        heapify(max_heap)

        for x,y in points:
            dist = -(x*x + y*y)

            if len(max_heap) < k:
                heappush(max_heap, (dist, x, y))
            else:
                if dist > max_heap[0][0]:
                    heappushpop(max_heap, (dist, x, y))

        return [[x,y] for dist,x,y in max_heap]