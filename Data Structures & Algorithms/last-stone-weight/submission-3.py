from heapq import heapify, heappop, heappush

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        """
            stones = [2,3,6,2,4]

            need a max heap to get the heaviest stones at each iteration
            [-6,-4,-3,-2,-2]
            -6 != -4, add -2 to heap
            [-3,-2,-2,-2]
            -3 != -2, add -1 to heap
            [-2,-2,-1]
            -2 == -2, do nothing
            [-1] - return 1
        """
        max_heap = [-s for s in stones]
        heapify(max_heap)

        while len(max_heap) > 1:
            y , x = heappop(max_heap), heappop(max_heap)

            if y != x:
                heappush(max_heap, y - x)

        return - max_heap[0] if max_heap else 0

