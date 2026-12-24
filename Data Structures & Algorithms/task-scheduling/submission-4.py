from collections import Counter, deque
from heapq import heapify, heappop, heappush 

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        """
            tasks = ["X","X","Y","Y,"Z","x"], n = 2
            x -> 3, y -> 2 z -> 1
            xyzxy.x -> 7

            use a queue to track which task to schedule next
            use a max_heap to track tasks and counts

            q = []
            heap = (-3,-2,-1)

            time, heap[0], q[0],
            1, -3
                - 3 + 1 = -2 < 0, q = [(3,-2)]
            2, -2
                -2 + 1 = -1 < 0, q = [(3,-2), (4, -1)]
            3, -1 + 1 = 0,
                q[0][0] = 3 = time
                t = q.popleft
                append t[1] to max_heap, = [-2]
            4,-2
                -2 + 1 = -1 < 0, q= [ (4, -1)], (6,-1)]
                q[0][0] = 4 = time
                t = q.popleft
                append t[1] to max_heap, = [-1]
            5, -1
                -1 + 1 = 0,
            6, heap is empty, q[0][0] = 6 = time
                t = q.popleft
                append t[1] to max_heap, = [-1]
            7
        """
        counts = Counter(tasks)
        max_heap = [-count for count in counts.values()]
        heapify(max_heap)

        q = deque()

        time = 0
        while q or max_heap:
            time += 1
            if max_heap:
                count = heappop(max_heap) + 1
                if count < 0:
                    q.append((time + n, count))
            
            if q and q[0][0] == time:
                count = q.popleft()[1]
                heappush(max_heap, count)

        return time
