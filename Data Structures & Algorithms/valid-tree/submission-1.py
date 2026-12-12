from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        """
            n=5
            edges=[[1,2],[0,1][2,3],[1,4]] -> true

            0 - 1 - 2 - 3
                |
                4

            map of  nodes to connected nodes
            0 - [1]
            1 - [2,4,0]
            2 - [3,1]
            3 - [2]
            4 - [1]

            0
                1
                    2
                        3
                            2 - skip came to 3 from 2, no nodes to process, return True
                        1 - skip, came to 2 from 1
                    4
                        1 - skip, came to 4 from 1, no nodes to process, return True
                    0 - skip, came to 1 from 0

            n=5
            edges=[[1,2],[0,1],[1,3],[2,3],[1,4]] -> false
            0 - [1]
            1 - [2,4,3,0]
            2 - [3,1]
            3 - [1,2]
            4 - [1]

            0 
                1
                    2
                        3
                            1 - already visited, return False
                            2 - skip, came from node 2
                        1 - skip, came to 2 from 1

                    4
                    3
                    0
        """ 
        # A tree with n nodes must have exacty n - 1 edges
        if len(edges) != n - 1:
            return False

        nodes = defaultdict(set)
        visited = [False] * n

        for a,b in edges:
            nodes[a].add(b)
            nodes[b].add(a)

        def validate(node:int, prev:int | None) -> bool:
            if visited[node]:
                return False

            visited[node] = True
            for c in nodes[node]:
                if c != prev and not validate(c, node):
                    return False
            
            return True

        return validate(0,None) and all(visited)

