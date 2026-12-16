from collections import defaultdict

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        """
            n = 5, edges = [[1,2],[0,1],[4,3]]

            n=5, nodes are from 0 to 4
            0 -> [1,2]
            1 -> [0,2]
            2 -> [1]
            3 -> [4]
            4 -> [3]

            node, prev
            0, -1
                v
                1,0
                    v
                    0 - skip, 0 = prev
                    2,1
                        v

                        1 - skip, 1 = prev

                2 - already visited, return

            1 - visited, return
            2 - visited, return
            3 - not visited, numComponents += 1 = 2

        """

        nodes = defaultdict(list)

        for a,b in edges:
            nodes[a].append(b)
            nodes[b].append(a)
        
        visited = set()
        res = 0

        def is_component(node:int, prev: int) -> None:
            if node in visited:
                return False

            visited.add(node)

            for n in nodes[node]:
                if n != prev and n not in visited:
                    is_component(n, node)

            return True

        for i in range(n):
            if is_component(i, -1):
                res += 1

        return res